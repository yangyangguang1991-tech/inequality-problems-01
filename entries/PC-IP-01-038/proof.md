# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

Four-block comparisons hold under dimension or amplitude conditions. At order two four blocks of size at most two require no amplitude condition. Concentration in a common Pauli basis improves the scalar curvature estimate at noninteger exponents.

PC-IP-01-038 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s356"></a>

## 356. Four arbitrary equal-length blocks with adjacent drops

<a name="s356-01"></a>

### Abstract

A block consists of $q$ repetitions of one Schmidt amplitude of a bipartite pure state, with $q$ a power of two. For register dimensions at most $8q$ on each side we allow four equal-length blocks with arbitrary nonincreasing nonnegative amplitudes. The ordered computational-basis state globally minimizes the order-two stabilizer Rényi entropy. When any ancillary qubits are allowed, the total amplitude difference among the first three blocks is at most $1/25$ times the difference between the third and fourth blocks, and a dyadic ladder can be added after the fourth block. Both results determine the fully optimal state.

The key difficulty lies in the simultaneous truncation of ranks $2q$ and $3q$. The distance between the former and the latter up to the next power of two is $q$. The theorem in [Section 345](proof.md#s345) does not apply. Here, the measurement of the positive operators at the eight positions of the cube is treated as a joint distribution. The margins of the four affine-independent points and the independence of the plane from the external points provide a linear certificate that can be verified with integers. Terms that remain difficult after adding one ancillary qubit are grouped with the adjacent truncations. For arbitrary registers we also use the moment bounds for spectral projections and compression to stabilizer codes.

<a name="s356-02"></a>

### Definitions

Let $d_A,d_B$ be the local Hilbert space dimensions, both powers of two. The Schmidt amplitudes of the pure state $\psi$ are $\mu_0\ge\cdots\ge\mu_{R-1}>0$, normalized to have squared sum one. Append zeros as needed. Using a computational basis marked by the binary expansion of non-negative integers, write

$$
\phi_\mu=\sum_{j<R}\mu_j |j,j\rangle,\quad
 F_2(\psi)=\frac1{d_A d_B}\sum_{W_A,W_B}
 |\langle\psi|W_A\otimes W_B|\psi\rangle|^4,\qquad
 M_2(\psi)=-\log_2 F_2(\psi).
$$

On each side, take all Hermitian Pauli tensor products of $I,X,Y,Z$. A drop occurs at a positive index $j$ when $\mu_{j-1}>\mu_j$. Relative amplitudes may be specified before normalization. The bracketed superscript $[q]$ indicates $q$ repetitions.

<a name="s356-03"></a>

### Theorem 38.1

Take $q=2^s,\ s\ge0$, and denote $D=4q$. The following two inequalities hold, both requiring $R\le\min(d_A,d_B)$.

- If $\max(d_A,d_B)\le 8q$, any four blocks of the spectrum can be chosen.

$$
(a^{[q]},b^{[q]},c^{[q]},e^{[q]}),\qquad a\ge b\ge c\ge e\ge0,\qquad a>0 .
 \tag{AJ1}
$$

- In registers of arbitrary size, all drops may lie in

$$
\{q,2q,3q,4q,8q,16q,\ldots\}.
$$

The amplitudes of the first four segments are in order $a,b,c,e$. If $3q$ is a decline point, the requirement is

$$
25(a-c)\le c-e .
 \tag{AJ2}
$$

If $3q$ is not a turning point, there is no need for amplitude conditions.

In each range, for all complex unitary transformations of the given spectrum, there is

$$
\max F_2=F_2(\phi_\mu)=
 \sum_{f:\mathbb F_2^3\to\mathbb F_2^h\ {\rm affine}}
       \prod_{v\in\mathbb F_2^3}\mu_{f(v)},\qquad
 \min M_2=-\log_2 F_2(\phi_\mu).
 \tag{AJ3}
$$

Here $2^h\ge R$ is arbitrary, and affine mappings allow degeneracy. The maximizing states form the orbit of $\phi_\mu$ under local Clifford unitaries and a global phase. A Clifford unitary maps the Pauli group onto itself by conjugation.

For (AJ1) with no tail put $(v_0,v_1,v_2,v_3)=(a,b,c,e)$. We may use the following formula directly.

$$
F_2(\phi_\mu)=
 \frac{\sum_i v_i^8+14\sum_{i<j}v_i^4v_j^4+168\prod_i v_i^2}
      {(\sum_i v_i^2)^4}.
 \tag{AJ4}
$$

Indeed, the image of an affine map on the block labels is a point, a line or the entire binary plane. The constant mapping has one mapping per point, each line has 14 possible mappings, and the surjective mappings total $4^4-4-6\cdot14=168$ types. The lower levels have $q^4$ choices, which exactly cancel out the corresponding factors in normalization.

| The relative amplitudes of the four blocks | Register dimensions covered by the proof | Maximum $F_2$ |
| --- | --- | --- |
| $9,6,3,1$ | At most $8q$ dimensions on each side | $177205645/260144641$ |
| $26,26,25,0$ | Any | $943555102649/1697399882649$ |
| $52,51,50,0$ | Any | $294645055264183/530143681414375$ |
| $77,76,75,25$ | Any | $1125290703643987/1649685238779375$ |

For example, in $q=4$, the first row covers all complex unitary operators with rank sixteen and at most five qubits per side. The last three rows are all on the boundary of (AJ2). The second part also allows four blocks of 10 and eight blocks of 6 to follow the last row, followed by normalization. The theorem does not require the tensor product decomposition of the Schmidt vectors to be preserved within the same amplitude block.

<a name="s357"></a>

## 357. A joint distribution on eight outcomes

<a name="s357-00"></a>

Let $\Omega=\mathbb F_2^3$. Continue using the unnormalized vector and its matrix elements from [Section 312](proof.md#s312).

$$
|\mathcal A_d\rangle=\sum_{f\ {\rm affine}}\bigotimes_{v\in\Omega}|f(v)\rangle,\qquad
 \mathcal B_d(L)=\langle\mathcal A_d|\bigotimes_v L_v|\mathcal A_d\rangle .
$$

In a pair of parallel planes, one plane is fixed, and the matrices on it are conjugated term by term. Denoted as $L_v^{[v]}$. When all matrices are semipositive, $\mathcal B_d$ is non-negative, and each factor follows a monotonic order of semipositivity.

Write $\Delta_j=\mu_{j-1}-\mu_j$. The coefficient matrix of the given spectrum is

$Z=U\operatorname{diag}(\mu)V^\dagger=\sum_j\Delta_j T_j$, where $T_j=U_j V_j^\dagger$. The subscripts refer to the previous $j$ columns. The projection families are respectively $U_jU_j^\dagger,V_jV_j^\dagger$. As explained in [Section 312](proof.md#s312) regarding vectorization and Cauchy–Schwarz, when expanding $F_2$, the real parts of the eight thresholds $j_v$ corresponding terms do not exceed the arithmetic mean of the projection families on both sides after substituting into $\mathcal B$. The coefficient is $\prod_v\Delta_{j_v}$. The weighted sums on both sides can be compared separately. The sorted state corresponds exactly to the number of affine mappings of $f(v)<j_v$. In particular, any rearrangement of the same set of thresholds has the same weights , even if this rearrangement does not maintain the cube structure.

Fix one side, and the dimension is denoted as $d$. $I_d$ is composed of $m$ positive semidefinite operators $E_i$, $\operatorname{tr}E_i=q w_i$, $d=Lq$, $i=0,\ldots,m-1$. For the character composed of eight colors $z=(z_v)$, let

$$
X_z=q^{-4}\mathcal B_d\big((E_{z_v}^{[v]})_v\big).
 \tag{AJ5}
$$

Then $X_z\ge0,\ \sum_z X_z=L^4$. The normalized joint distribution has two types of marginal relationships.

<a name="s357-01"></a>

### Four independent positions

The four non-coplanar points form an information set, meaning the four augmented vectors $(1,v)$ are linearly independent. Their complement is also an information set. Therefore, the unnormalized reduction matrix of the vectors at these four points is the identity matrix, and the edge mass of the four colors is the product of their four $w_i$ vectors.

<a name="s357-02"></a>

### Plane and external point

Four possible outcomes on a fixed plane, and the conditional distribution for any external position is $w_i/L$. Here and below, if the conditional event mass is zero, use the cross-product equation. In fact, replacing the other three external positions with the identity matrix, the affine labeled rows and columns are equal at these three points, and thus equal on the entire parallel surface. The remaining point gives the trace of the matrix, and the four points inside the plane give the planar form in [Section 313](proof.md#s313).

$$
\Phi_d(B_1,B_2,B_3,B_4)
  =d^{-1}\sum_W\prod_{i=1}^4\operatorname{tr}(B_i W).
 \tag{AJ6}
$$

Any plane containing an even number of conjugate positions has the transpose signs canceled out, where the original matrix is used. This proof does not require the exchange of individual $E_i$ elements.

Below, only these two sets of equations and $X_z\ge0$ are used to establish finite comparisons. The equations can sum the arrangements of colors, without requiring the actual $X_z$ to remain unchanged under affine renumbering of vertices.

<a name="s358"></a>

## 358. Integer certificates for the distributional comparison

<a name="s358-00"></a>

The weights for the three colors below are sufficient for use. Each color represents the difference in nested projections in order. If a certain threshold does not appear in the spectrum, it can be supplemented with a frame before partitioning. Its coefficient remains zero.

| $L$ | $m$ | $w$ | The color is less than the rank corresponding to $1,2,3,4$, denoted in $q$ units |
| --- | --- | --- | --- |
| 4 | 4 | $1,1,1,1$ | $1,2,3,4$ |
| 8 | 4 | $1,1,1,5$ | $1,2,3,8$ |
| 8 | 5 | $1,1,1,1,4$ | $1,2,3,4$ |

Pay special attention to the second line: colors less than 4 allow all labels. The unit matrix is placed in this position.

<a name="s358-01"></a>

### Row vector

Let $p$ be a non-decreasing color string of length four, sorted in dictionary order. $A_p(z)$ is the number of information sets for a color multiset of $p$. $k<m-1$ is defined as follows

$$
B_{p,k}(z)=
 \sum_{\substack{H\text{  is a plane }\\ \operatorname{sort}(z|_H)=p}}
 \left(\frac L4\,\#\{v\notin H:z_v=k\}-1\right).
$$

Since these $k$ all have $w_k=1$, as per [Section 357](proof.md#s357)

$$
\sum_z X_z A_p(z)=56\,\frac{4!}{\prod_i n_i(p)!}\prod_{j=1}^4 w_{p_j},
 \qquad \sum_z X_z B_{p,k}(z)=0 ,
 \tag{AJ7}
$$

Here, $n_i(p)$ represents the multiplicity of color $i$. The full cube has 14 planes and 56 information sets. According to listing all $A$ first and then $(p,k)$ in order of $B$, the vector composed of these integers is denoted as $H(z)$, and $b_0$ is marked at the right end of (AJ7).

<a name="s358-02"></a>

### Objective function

The eight ascending color thresholds are $r_1,\ldots,r_8\in\{1,2,3,4\}$. Defined as follows

$$
C_r(z)=\prod_{j=1}^8\left(\#\{v:z_v<r_j\}-j+1\right)_+ .
 \tag{AJ8}
$$

Positions that have not been used are selected in ascending order of the threshold, so $C_r(z)/8!$ is the proportion of arrangements that satisfy the constraints. Even when multiple thresholds are equal, this proportion remains accurate. Therefore, $\sum_z X_z C_r(z)/8!$ is the average of the arrangements divided by the projection value of $q^4$. Let $X^*$ be the sorted projection value. It also represents the count of all $L^4$ scalar block labels after merging them according to their respective colors, as each mapping has $q^4$ low-order extensions.

For a nonnegative integer linear combination $C$ of inequalities (AJ8), let $g_0$ denote the greatest common divisor of the $C(z)$. Each certificate comprises a positive integer $d_0$ and a sparse integer vector $u$. Verify the following identity.

$$
g_0\, u\cdot H(z)\ge d_0 C(z)\quad(\text{ all  }z),\qquad
 g_0\, u\cdot b_0=d_0\sum_z X_z^* C(z).
 \tag{AJ9}
$$

After multiplying the first formula by $X_z$ and adding them together, using (AJ7) and the second formula, the required upper bound is obtained. The coordinates of $u$ can be negative. In the appendix, vector coordinates are counted from 0, and all unlisted coordinates are zero.

<a name="s358-03"></a>

### Lemma 38.2

If $L=m=4$, then the average value of all 165 non-decreasing threshold values $r$ is an upper bound when in sorted order.

<a name="s358-04"></a>

### Proof

Appendix AJ1 lists 165 integers (AJ9) in dictionary order. For each $z$, (AJ8) and $H(z)$ remain unchanged under affine renumbering. The ordered information set is selected as the image of $0,1,2,4$, yielding all $56\cdot24=1344$ renumberings. The four-color $4^8$ characters are divided into 271 orbits. The sorting distribution combines 11 non-zero terms, including four constants, six parallel faces, and one surjective map with four colors appearing twice each, with a mass of $1,14,168$. AJ1 tests $165\cdot271=44\,715$ inequalities and all right-hand side equations. All data are integers, and the program does not call an optimizer. $\square$

This provides the main inequality for the $D$ dimensions on both sides, where $E_i$ denotes a continuous $q$-column projection. Pure zero bits can also be added to smaller registers. The lemma will later be used for the compressed projection.

<a name="s358-05"></a>

### Corollary · Plane Proofs

In $D$ dimension, when any four threshold values are those in $q,2q,3q$, (AJ6) is no greater than the value of the sorting projection. Set the remaining four positions to the identity matrix using Lemma 38.2. The 56 positions where the four restricted points are not coplanar exactly equal to the product of four traces. The remaining 14 positions all equal $D$ multiplied by a plane form. A comparison suffices. The plane form is symmetric with respect to the four factors, and no further averaging of permutations is required.

<a name="s359"></a>

## 359. A failed termwise inequality at eightfold dimension

<a name="s359-00"></a>

In $8q$ dimension, $P_1,P_2,P_3,P_4$ is a nested rank $q,2q,3q,4q$ projection, denoted as $P=P_3$. Define

$$
D_m(n,i,j)=q^{-4}
 \big(\text{ permutation average for the sorted state }-\text{ permutation average for projections }\big).
 \tag{AJ10}
$$

Of the eight positions, $i$ carry $P_1$, $j$ carry $P_2$ and $n-i-j$ carry $P$. On the remaining $8-n$ positions place the identity if $m=4$, and if $m=5$ place $P_4$. Use the same convention for the sorted state. The finite lemma below follows from (AJ7) through (AJ9).

<a name="s359-01"></a>

### Lemma 38.3

All the following differences are non-negative.

- $D_4(4,0,2)$. Additionally, for $n=6,7,8$ and $2\le i+j\le4$, $D_4(n,i,j)$ is present. The only exception is $(7,1,1)$.

- $D_5(n,i,j)$’s five set of parameters

$$
(4,1,1),\quad(5,1,1),\quad(5,1,2),\quad(5,2,1),\quad(7,1,1).
$$

- For $n=7,8$ and $(i,j)=(1,0),(0,1)$, the following two combinations are non-negative respectively.

$$
4D_4(n,i,j)+D_4(n,0,0),\qquad
 D_4(n,i,j)+D_4(n,2i,2j).
 \tag{AJ11}
$$

<a name="s359-02"></a>

### Proof

The targets in Appendix AJ2 construct the targets according to the listed list. For four colors, there are 36 single targets and 8 combinations. For five colors, there are 5 single targets. For each number of colors, all affine block labels in $L=8$ are mapped according to (AJ5) and the direct computation of the sorting right-hand side is performed. The $5^8$ characters for five colors are divided into 1000 orbits under the same affine group. AJ2 examines separately the $44\cdot271=11\,924$ and $5\cdot1000=5\,000$ integer inequalities and the corresponding right-hand equations. $\square$

<a name="s359-03"></a>

### Why use combinations

Only (AJ7) and non-negativity cannot imply $D_4(8,1,0)\ge0$. Appendix AJ3 provides a distribution of 77 non-zero orbits with a total mass of 4096. The molecules on each orbit are divided by $943506585$ as the total orbital mass, which is distributed evenly within the orbits. It satisfies all (AJ7), but the linear target corresponding to the projection values of one $P_1$ and seven $P$ is

$$
\frac{1}{8}\sum_{z:\ \max z<3} X_z\,\#\{v:z_v=0\}
 =\frac{32391}{2141}>15.
 \tag{AJ12}
$$

The sorting value is 15. AJ3 directly checks 140 equations and the corresponding scores. This distribution merely refutes the sufficiency of the above finite conditions for a single objective. This paper does not implement it as a physical projection.

<a name="s360"></a>

## 360. Arbitrary amplitudes with one extra qubit

<a name="s360-00"></a>

Let the dimension on one side be $8q$. Take the projection family from [Section 359](proof.md#s359), denoted as

$$
x=a-b,\quad y=b-c,\quad z=c-e .
$$

The coefficient of the fourth threshold is $e$. If $z=0$, then all actual thresholds are powers of two. In this case, the information set is selected in increasing order of rank, and the skipped labels are generated by the affine mapping of lower-rank labels, without exceeding the corresponding dyadic thresholds. The upper bound on the product of traces over the information set is exact, as described in [Section 325](proof.md#s325). Here we take $z>0$. Positions with a rank not exceeding $3q$ are called restricted points, while those with a rank of $q,2q$ are called small points. Let the number of restricted points be $n$, and the number of small points be $k=i+j$.

<a name="s360-01"></a>

### Remove the high threshold

If the constrained points form the entire cube, the remaining positions can be treated as an identity matrix. The sorting values remain unchanged, as the values at the constrained points are less than $4q$. Such labels form a closed coordinate space under affine combination. Therefore, $n\ge5$ implies $D_5(n,i,j)\ge D_4(n,i,j)$. If the small points themselves form the entire cube, only the small points should be retained, and the sorting values remain unchanged, since the first $2q$ labels form a subspace. The small points are the dyadic threshold, and this method specifically handles all terms in $k\ge5$.

<a name="s360-02"></a>

### At most five restricted points

If the constrained points are affine independent, use the information set to complement the external rank $4q$ position, yielding a precise trace product upper bound. The remaining points can only be four coplanar points or five points. Among the five points, there is exactly one plane. Keep this plane and the point with the smallest rank outside the plane. The three points outside the plane are scaled to identity matrix. The ordering values remain unchanged, and the obtained upper bound is given by (AJ6) multiplied by the rank outside the plane.

When all points in the plane are $P$, use $E\le7/9$ according to Theorem 34.2. When there is only one small point, use $G\le7/9$ according to Theorem 36.1, and select the lowest rank points. When there are at least three small points, select the three lowest rank points in the plane. The quadratic constraint or $3q$ constraint for the fourth point is automatically satisfied. When there are exactly two small points, there are three possible cases.

- Both are $P_1$. The two labels of the other party differ by a translation of less than $q$, while the first $3q$ labels remain unchanged. The upper bound for the three traces is accurate.

- Both are $P_2$. Using $D_4(4,0,2)\ge0$, according to the argument in [Section 358](proof.md#s358) of the plane inference, 56 information sets are eliminated to obtain a bound on the plane. The remaining four positions are filled with $8q$-dimensional identity matrices.

- One $P_1$ and one $P_2$. If $n=4$, use $D_5(4,1,1)$ directly for the full permutation average. If $n=5$, apply $D_5(5,1,1),D_5(5,1,2),D_5(5,2,1)$ according to the three possible values at the fifth point. Apply the lemma once to each entire multiset in these three classes. Its other orderings must not be counted again.

<a name="s360-03"></a>

### Six to eight restricted points

$n=6,\ k=0$ Use Theorem 34.2; $k=1$ Use $Z_5\le17/27$ obtained in [Sections 346](proof.md#s346)–347. The ordering values are accurate for both small points, as the labels of individual small points exhibit symmetry among the three retained blocks. Specifically, the affine transformation that fixes the deleted block acts uniformly on the other three blocks, and the lower positions can be shifted arbitrarily. $n\ge6,\ 2\le k\le4$ is entirely compared using Lemma 38.3, where $(7,1,1)$ uses the actual $P_4$. Only $n=7,8$’s $k=0,1$ remains, while $k=2$’s two identical small point terms are retained for use below.

Fix such $n$. All differences are calculated using $D_4$ enlarged at a high threshold, while the mixed term of two small points is still treated separately as before. Set $A=D_4(n,0,0)\ge0$. Non-negativity is guaranteed by Theorem 34.2. $u=1,2$ marks the type of small points, $B_u$ represents the difference involving only one such small point, and $C_u$ represents the difference involving two similar small points. $C_u\ge0$, and it follows from (AJ11).

$$
B_u\ge-\min(A/4,C_u)\ \ge-\tfrac12\sqrt{AC_u}.
$$

Let $s_1=x/z,\ s_2=y/z$. Excluding the common weights $\binom8n e^{8-n}z^n$ and $q^4$, the difference between the sorted values of the used terms and the actual values is at least

$$
A+\sum_{u=1}^2\left[n s_u B_u+\binom n2s_u^2 C_u\right]
 \ \ge\ \left(1-\frac{n}{4(n-1)}\right)A .
 \tag{AJ13}
$$

This is for each $\sqrt{C_u}s_u$ formula. A single negative term consumes at most $n^2 A/(16\binom n2)$. The entire group is omitted when the common weight is zero. At $n=8$, regardless of $e$, the weights of this group are positive. Therefore, the overall equality requires $D_4(8,0,0)=0$. Here both $B_u$ are non-negative, and the multi-set of all $n=8$ restores their respective average upper bounds.

The above proof applies to a one-sided weighted sum. Both sides are processed independently, and then the arithmetic mean from [Section 357](proof.md#s357) is used. Registers less than $8q$ are padded with zeros first. [Section 364](proof.md#s364) will handle all equalities and explain how to remove the padding.

<a name="s361"></a>

## 361. Grouping and compression with unrestricted ancillas

<a name="s361-00"></a>

Now the second range of [Section 356](proof.md#s356) is allowed. Let $r=3q$, $P$ be projections of rank $r$, and $P_1,P_2$ be a projection of rank $q,2q$ nested within it. If $3q$ does not decrease, the proof using powers of two is directly applied. Otherwise, on one side, let

$$
\alpha=(a-b)/(c-e),\qquad \beta=(b-c)/(c-e),\qquad
 \delta=\alpha+\beta\le 1/25,\qquad U=P+\alpha P_1+\beta P_2 .
 \tag{AJ14}
$$

Here, $U$ does not refer to a unitary matrix. Fix all positions and thresholds greater than $r$, and use $U$ for the remaining $n$ positions. The common weights contain $(c-e)^n$. For $n=6,7,8$, all large thresholds are scaled to an identity matrix, while the sorting values remain unchanged. After scaling, they are fixed according to $n$. Only the averages of the values at all positions of the constrained points need to be taken. In fact, for each position choice, the large threshold has the same total weight for all assignments at the other positions, i.e., $e^{8-n}$.

$n\le5$ When this is the case, the affine-independent cases of restricted points are solved term by term. The remaining cases are identical to [Section 360](proof.md#s360). Only the planar forms of four $U$ need to be compared. When the four restricted points lie in the same plane, the minimum external threshold is retained. If there are five restricted points, the $U$ outside the plane contributes its trace. The reason why amplification is harmless is that the difference between any external label and the selected external label is equal to the difference between the in-plane labels, which is less than $D$. Therefore, only the following four normalized quantities need to be processed

$$
\frac{\Phi_d(U,U,U,U)}{r^3},\qquad
 \frac{1}{\binom8n\,r^4}\sum_{|S|=n}
 \mathcal B_d\big((U^{[v]})_{v\in S},(I)_{v\notin S}\big),
 \qquad n=6,7,8 .
 \tag{AJ15}
$$

Here, the plane is also denoted as $n=4$. During expansion, the total number of occurrences of $P_1,P_2$ is called the frequency $k$. The sum of the weights for each frequency is $\binom nk\delta^k$. In the cube case, $k\ge5$ has been resolved by small points covering the entire space, and $k\ge3$ for the plane has also been resolved by three small points. $k=1$’s sorting value is the product of $k=0$ value, the small rank, and $r$. The four target values of $k=0$ are in the order of $n=4,6,7,8$.

$$
L_0=7/9,\quad N_0=17/27,\quad M_0=5/9,\quad M_0=5/9 .
 \tag{AJ16}
$$

<a name="s361-01"></a>

### How to apply Lemma 38.2 after compression

Given a stabilizer code $\Pi$ of rank $D$, apply Clifford to make the ancillary qubits all zero. For the compression of the three projections on the main block, take their images in the space. They remain nested, with the dimension at most $q,2q,3q$. Select three nested extended spaces in descending order. First, select a space of dimension $3q$ that contains the maximum image. Then, in that same space, select a space of dimension $2q$ that contains the intermediate image. Finally, within the second space, select a space of dimension $q$ that contains the minimum image. The projections of these three images respectively govern the corresponding positive contractions.

Therefore, the main block contribution in (AJ15) is averaged over all permutations after fixing $i,j$, and does not exceed the ranking value. For the cube, Lemma 38.2 is applied, and empty positions are treated as a $D$-dimensional identity matrix. For the plane, its planar corollary is used. Here, the main block is the part where each row and column at each restricted point lies within $\Pi$. When there are at least six restricted points, the affine labeling is zero over all auxiliary positions of the cube. For the plane, (AH6) is directly applied. What is required for the conjugate plane is the conjugated code, which, after standardization, has zero high bits.

Using the same Clifford normalization does not change the above matrix elements. This also directly stems from the vectorization in [Section 312](proof.md#s312): the four Pauli matrices remain unchanged under Clifford conjugation. When estimating the parts other than the main block, only the comparison in this paragraph applies to $2\le k\le4$, while for the plane, only $k=2$ is required.

<a name="s362"></a>

## 362. A uniform error estimate near a stabilizer code

<a name="s362-00"></a>

The commuting Pauli group $H$, selected for $P$ in [Section 347](proof.md#s347), is generated by labels satisfying $|\operatorname{tr}(PW)/r|>1/\sqrt2$. Let $g=D|H|/d$ be the maximum probability when performing a joint measurement $P/r$, and denote it as $1-t$. Assuming $g=1,\ 0\le t\le1/20$ in this section, the projection of the maximum probability $\Pi$ has rank $D$.

<a name="s362-01"></a>

### Constant term

For the terms in (AJ15) that appear only as $P$, the deficit relative to (AJ16) is at least $t/2$. The plane is given by (AH17), with a density matrix $\rho=P/r$. The two components in the equation are squared as $1-t,t$. The local proof of this equation requires only such a principal block. For the cube, $P/r$ is also used as the specified input. Six points use a line from $j=5$ in [Section 349](proof.md#s349) (AI11), seven points use a line from $j=6$, and eight points are first enlarged to an identity matrix before being processed with seven points. The targets for seven and eight points are both $5/9$.

Specifically, let the three coefficients of (AI11) be $d_j,e_j,b_j$ and $j=5,6$. For $\rho$, first perform a pure state decomposition and then use Cauchy–Schwarz. The average of the cross component products is at most $\sqrt{t(1-t)}$. Thus, the deficit is at least

$$
t\big[(1-t)d_j+e_j-2t b_j\big].
 \tag{AJ17}
$$

Take $t\le1/20$, with $1/4$ as the scaling factor and $\sqrt t$ within it. The two brackets are not less than $664589/432000$ and $111323/144000$ respectively, and both are greater than $1/2$. The linear term is controlled item by item through the semipositive comparison between (AH2) and (AI11), and the specified input is obtained by dividing the small projection by the trace.

<a name="s362-02"></a>

### Two times and more times

For each case, only those with at least one $P$ should be considered. Choose such a $P/r$ as the specified input, and $P,P_1,P_2$ or the identity matrix is used elsewhere. Due to $P_i\le P$, every non-empty projection $F$ satisfies the condition.

$$
\operatorname{tr}F\le r,\qquad
 \operatorname{tr}((I-\Pi)F)\le rt .
$$

In [Section 332](proof.md#s332), (AG20) is estimated on two sets of information. The position of unilateral selection is denoted by $\|EFG\|_{\rm HS}^2\le\min(\operatorname{tr}(EF),\operatorname{tr}(GF))$, where $E,G$ represents block projection or the identity matrix. For bilateral selection, $F$ is written as $F^2$, and the upper bounds of the traces on both sides correspond to the respective sides. Therefore, the same estimation for each marker remains valid, without the need for all projections to be identical. The counts of each marker are also independent of the projections.

Let the three terms in the table of (AG19) be $A_j,B_j,C_j$, and the variables be $\sqrt t$ and $j=n-1$. Take $j=3$ as the plane. These terms only include contributions beyond the main block. The absolute value of this normalized part for two blocks of mass with the same specified input is at most

$$
(1-t)A_j+2\sqrt{t(1-t)}B_j+t C_j\le40t^2 .
 \tag{AJ18}
$$

Appendix AJ4 scales $1-t$ to 1, extracts $t^2$, and then scales $t,\sqrt t$ in the remainder term. When $j=3,5,6,7$ occurs, $98/5,\ 3333/160,\ 3471/160,\ 28313/800$ is obtained sequentially. In particular, (AJ18) does not replace the small projection’s relative leakage ratio with $t$. The denominator used is uniformly $r$.

The arrangement of the main blocks has been compared in [Section 361](proof.md#s361). Thus, the sorting differences of the four (AJ15) types are at least

$$
\frac t2-40t^2\sum_{k=2}^4\binom8k\delta^k
 \ \ge\ \frac{62949}{156250}t .
 \tag{AJ19}
$$

Here $\delta\le1/25$ is used. Therefore $t>0$ is strict. When $t=0$ occurs, all three projections lie within the main block, and the comparison of each multiset is performed directly using Lemma 38.2.

<a name="s363"></a>

## 363. A uniform margin away from the principal block

<a name="s363-01"></a>

### Six-point estimate

Use $E,V$ defined in [Section 313](proof.md#s313). In all cases other than those described in [Section 362](proof.md#s362),

$$
V\le 0.536,\qquad E<0.733 .
 \tag{AJ20}
$$

All decimals are exact rational numbers. The second equation is derived from $E^2\le V$ and $0.536<0.733^2$. The first equation has the following branches.

- At the maximum probability $x=1-t\le1/2$, [Section 349](proof.md#s349) provides $Z_5\le1/4+3\cdot0.324/4$. The specified input is denoted as $P/r$. When the two defects occur on different surfaces, $V$ results. $g\ge4$ is already included here.

- If $x\ge1/2$ and $g\le1/2$, rows 1–11 in [Section 347](proof.md#s347) provide $V\le0.536$. If $g=1,\ t\ge0.07$ and $x\ge1/2$, rows 12–13 provide $V\le0.535$.

- If $g=2$ and $x\ge1/2$, then $1/3\le t\le1/2$. Using $E_c$ in [Section 349](proof.md#s349) and the third line of (AI8). Let $C$ be the sum of squared measurement probabilities, and $s=3/2,\ u=0.147$. There

$$
\begin{aligned}
 E_c&\le s C^2+\max\{(1/s-x)^2+ut,2xu\}(1-sC),\\
 V&\le1/4+(4/3)(E_c-C/2+1/24).
 \end{aligned}
$$

Substitute $C=x^2,x^2+ut$, and take the two candidate expressions that yield the maximum value respectively.

- If $g=1,\ 0.05\le t\le0.07$, then take $s=3/4,\ f=4tx,\ \lambda=1/2$ from (AI7)–(AI10). Write it out clearly as

$$
\begin{aligned}
 M&=(1/3+t)^2+t^2,\quad b_*=\max\{(1/3+t)^2/2+t^2,1/9+t^2,2tx\},\\
 E_c&\le sC^2+b_*(1-sC)+sM(M-b_*)_+,\\
 E&\le 1/2+s[C^2+2tx(1-C)-C/2],\\
 V&\le(2-f)E_c+fE-5C/4+1/3 .
 \end{aligned}
$$

Substitute $C=x^2,x^2+t^2$, and take the three candidate expressions for $b_*$ as well as the two branches of the difference term.

The upper bounds in the last two cases are convex with respect to $C$. AJ4 transforms the polynomial obtained by subtracting each candidate upper bound from $0.536$ into the Bernstein basis. There are 16 branches, and all 104 coefficients are positive. The minimum is $35167/144000000$. The degrees of the two intervals are 4 and 6, as can be directly seen from the above formula. This proves (AJ20).

<a name="s363-02"></a>

### Compare the four sums

The zero-degree terms at six or more points are at most $V$. At seven or eight points, they can be enlarged to six points with two deviations on opposite sides. The zero-degree terms on the plane are $E$. The first-degree terms on the plane and the first-degree terms at six points are still controlled by (AH2) and $Z_5\le N_0$ from Lemma 37.2. The quadratic terms on the plane are at most $4/9$, and the quadratic and quartic terms at six points are also at most $4/9$, as two small points can be inserted in the free labels at three or four points. Hence the respective gaps from the sorted values are at least

$$
L_0-0.733-6\delta^2(4/9),\qquad
 N_0-0.536-(4/9)\sum_{k=2}^4\binom6k\delta^k .
$$

For $n=7,8$, the relative ordering of the linear terms exceeds at most $(2/3)(N_0-M_0)$ due to $Z_7\le Z_6\le Z_5\le N_0$. The quadratic terms require the retention of the distance between the sorting labels. Let the two low ranks be $iq,jq$ and $i,j\in\{1,2\}$. As described in [Section 346](proof.md#s346), select one non-empty representative from each of the other three pairs, ignoring its partner, using the planar form of (AH2). The upper bound normalized according to $q^4$ is $7ij$. With the same normalization the sorted value is

$$
7ij-3\big(ij-\min(i,j)\big).
 \tag{AJ21}
$$

In fact, the block numbers of the two small tags are the same, with $\min(i,j)$ possibilities, and each has seven valid extensions. When the block numbers are different, they must be 0 and 1. In the other three pairs, at least two pairs must be retained, so the representatives of these two pairs can only be selected independently from blocks 0 and 1. The third representative is determined by the affine relation and also falls within 0 and 1, thus yielding four extensions. The lower-level freedom gives $q^4$. Therefore, each quadratic term exceeds $6/81$ at most when normalized to $r^4$.

The cubic or quartic terms can be compared term by term if the points form a full space. Otherwise, they form a plane. Select three points of the lowest rank within the plane, and the product of their ranks is $p\le8q^3$. Then select one point outside the plane with rank $P$. The trace upper bound is $3qp$. For sorting, any allowed assignment of the three points is acceptable, and the points outside the plane can choose any of the first $2q$ labels, and the remaining labels are also valid. Since the fourth small threshold that may occur in the plane is not less than the largest of the three selected values, and it is a power of two. Therefore, the sorting value is at least $2qp$, and the difference divided by $r^4$ is at most $8/81$.

In summary, the sorting difference of $n=7,8$ is at least

$$
M_0-0.536-\frac{2n}3\delta(N_0-M_0)
 -\binom n2\delta^2\frac6{81}
 -\frac8{81}\sum_{k=3}^4\binom nk\delta^k .
 \tag{AJ22}
$$

Take $\delta=1/25$, in the order of $n=4,6,7,8$. The four lower bounds are

$$
1823/45000,\quad 173764/2109375,\quad 2116/703125,\quad 398/6328125 .
$$

They are all strictly positive. Each actual $3q$ spectral drop has a set of $n=8$ weights with positive values. Therefore, equality cannot be achieved outside [Section 362](proof.md#s362), and the second range of theorem 38.1 is also proven.

<a name="s364"></a>

## 364. Equality and two adjacent stabilizer codes

<a name="s364-00"></a>

First, explain which truncated equalities the total equal sign can restore. In the arithmetic mean in [Section 357](proof.md#s357), the arithmetic mean of the projection values on both sides of each actual threshold arrangement has a non-negative difference, and the total equal sign makes these differences zero one by one. The weighted sums on each side must also reach the upper bound.

If $3q$ does not decrease, all thresholds are powers of two, and [Section 326](proof.md#s326) can be used directly. If $3q$ decreases, consider the set in which all eight positions do not exceed $3q$. In the first register range, first $D_4(8,0,0)=0$ appears via (AJ13), and then all actual occurrences of $n=8$ multisets reach the average upper bound of permutations. In the second range, (AJ19) and (AJ22) force the presence of $t=0$ on both sides, and Lemma 38.2 yields the same conclusion. When all eight thresholds are equal and greater than $3q$, the dyadic comparisons become equal term by term. The auxiliary zero position merely multiplies each actual truncated tensor by a uniform rank-1 zero-state projection, with an additional affine count of 1. Therefore, the above equality relations hold directly in the original register.

Use the largest truncation $T_R$ at all eight positions. The equality above shows that $|T_R\rangle/\sqrt R$ attains the flat-spectrum optimum. Use the bipartite stabilizer normal form at power-of-two ranks and Theorem 33.1 at rank $3q$. As in [Section 326](proof.md#s326) choose local Cliffords and a global phase to transform $T_R$ to the identity embedding on the first $R$ coordinates. Due to $T_j=U_jU_j^\dagger T_R$, all smaller truncations are now nested projections in the same coordinate space. The values of the unilateral projection remain unchanged under Clifford transformation.

Let $P$ be the rank $3q$ projection. Each projection with a real quadratic rank is a stabilizer code projection, because its flat paired states have $F_2=1$. By the eight-point equality in Theorem 34.2,

$$
P=\Pi_D-S,\qquad S\le\Pi_D ,
 \tag{AJ23}
$$

Here, $\Pi_D,S$ is the stabilizer code projection of rank $4q,q$. All truncations greater than $3q$ include $\Pi_D$. In fact, if a Pauli matrix fixes more than half of the dimensions on $\Pi_D$, it cannot be anti-commutative on any code stabilizer, and it cannot act as a non-standard logical Pauli matrix on the code. According to [Section 321](proof.md#s321), convert all major truncations and $\Pi_D$ into the initial segment, and convert $S$ into the last $q$ block.

If $2q$ is an active drop, the stabilizer code of rank $2q$ is given by an $+1$ invariant space consisting of a non-trivial signed logical Pauli operator in $\Pi_D$. Since it is orthogonal to $S$, this Pauli operator is $-1$ in $S$. At the two standard block labeling positions and any lower positions, the Pauli that can act in this way must be non-identity $Z$ characters at the two labeling positions, allowing multiplication signs. It cannot flip the labeling, nor can it act non-trivially at free lower positions. Thus, the projection of rank $2q$ is precisely the sum of two complete retained blocks.

If $q$ is an active drop, place the small projection $A$ at two positions, and $P$ at the remaining six positions. Since $P$ is now diagonal, the six points force the row and column affine labeling to be identical. Therefore, the two small positions only use the non-negative diagonal elements of $A$. Fix the coordinates at these two positions. If the block numbers are the same, the other three pairs have $7q^2$ extensions. If the block numbers are different, there are only $4q^2$ extensions. This is the fully paired case of (AJ21), where any two distinct retained blocks can first be assigned to numbers 0 and 1. Therefore, each position choice is at most a permutation value. The average equality of permutations forces all positive diagonal elements to be within one block. The positivity then implies that $A$ is supported on this block. Equality of the ranks forces it to be the full block projection.

The fixed deletion block affine transformation allows arbitrary permutation of the remaining three blocks. Due to the nested small truncations, both the $q$ and $2q$ blocks can be sent to the initial stage simultaneously. This transformation is implemented by Clifford operations at the labeling positions, while all large truncations are preserved. A conjugate transformation is applied on the other side, thereby standardizing $T_j$ as well. Conversely, the local Clifford only changes the order and sign of the Pauli representations, without altering $F_2$. This proves all equalities, and Theorem 38.1 is established. $\square$

<a name="s365"></a>

## 365. Recomputing the certificates

<a name="s365-00"></a>

The integer certificates are sought via finite linear programming. For (AJ9), each signed multiplier is first expressed as the difference of non-negative variables, requiring equality at the labels used in the ordering distribution, while the remaining labels form inequalities. Then, the sum of absolute values of the multipliers or their positive weighted sums is minimized. Numerical solutions yield candidate sparse supports. AJ1 uses rational approximations, and AJ2 employs square matrices on active rows for rational elimination. After clearing denominators, all constraints are rechecked. The proof only requires the last integer. The return status and numerical tolerance of the solver do not affect the proof. AJ3 is a rational distribution recovered using the original problem basis under the same relaxation conditions.

The cross-computation program only reads the integer data in the appendix, and processes the $4^8$ and $5^8$ characters separately. It generates 14 planes using two values of seven non-zero linear functionals. The results are combined based on the color histogram and the frequency of the color multisets for each plane. The number of each information set is obtained by subtracting the planes from all four-element subsets. The target weights are also adjusted: first, the highest color position is selected, then the thresholds and multiplicities that can be assigned to it are enumerated, and subsequently other positions are processed recursively. The right side consists of affine-signed constant terms and three independently enumerated directions. In the table below, the directly covered numbers are counted once for each character and each certificate.

| $L,m$ | Number of certificates | Comparison on the orbit | Direct coverage number of all characters | Among which strictly |
| --- | --- | --- | --- | --- |
| $4,4$ | 165 | 44,715 | 10,813,440 | 4,324,180 |
| $8,4$ | 44 | 11,924 | 2,883,584 | 2,055,848 |
| $8,5$ | 5 | 5,000 | 1,953,125 | 1,539,996 |
| Total | 214 | 61,639 | 15,650,149 | 7,920,024 |

AJ4 uses rational equidistant nodes and Newton differences along with Bernstein coefficients to verify (AJ20), while calculating the remainders of (AJ17)–(AJ22). The cross-program uses rational interval operations on the two intervals of (AJ20), dividing $[0.05,0.07]$ into 37 segments and $[1/3,1/2]$ into 11 segments, both yielding strict upper bounds. Within the first paragraph range, the upper bound of $b_*$ can be directly taken, since $1-sC-sM>0$, where the entire expression with a positive part is monotonically non-decreasing for $b_*$. AJ4 also checks item by item the 784 possible positions and ranks for (AJ21). In [Section 356](proof.md#s356), the four values are further computed using the sum of squares with two additional translations.

<a name="s365-01"></a>

### Constraints

The (AJ7) used in $8q$ dimensions contains dimension information. If all additional degrees of freedom are directly used as the final color in a larger space, the out-of-plane coefficients and the right-hand side of (AJ7) will change. There is no unconditional dimensionality reduction theorem derived from $8q$ dimensions to all dimensions mentioned above. The constant 25 of (AJ2) is sufficient, but it has not been proven optimal. If $q,3q$ decreases while $2q$ does not, then (AJ2) is not required, and the theorem in [Section 345](proof.md#s345) provides the conclusion for any register.

<a name="s366"></a>

## 366. Scope of the adjacent-block reduction

<a name="s366-00"></a>

[Open Quantum Problems E27](references.md#r230) distinguishes arbitrary embeddings from small registers. At order two the rank-eight theorem is credited to Saturnboots. General rank nine remains open. version two of Sierant’s preprint [R209](references.md#r209) presents theorems regarding dyadic ladder spectra up to rank six. Xiao’s rank-7 project [R224](references.md#r224) and Kang’s two-side three-qubit project [R237](references.md#r237) have their respective applicability ranges. The rank-7 problem in Left to Solve [R205](references.md#r205) remains displayed as open according to the verification criteria of this platform. Here, the project descriptions, question bank status, and independent review are recorded separately.

Donahue’s research material [R266](references.md#r266) discusses the counting ratios of ordered states and machine verification. This paper retains the number of occurrences of each threshold, allowing the merging of all position arrangements within the same count. [Section 359](proof.md#s359) also covers count combinations. These operations rely on the same set of Schmidt amplitude differences, and cannot be used to claim that any eight mutually independent projections individually satisfy the optimal bound.

<a name="s366-01"></a>

### Choice of the four blocks

The rank bound applies to the number of nonzero amplitudes, not the number of distinct positive levels. Four repeated levels can therefore lie outside the small-rank cases.

<a name="s366-02"></a>

### Still need to be resolved

Under the conditions of removing dimension and amplitude difference for (AJ1), it is first necessary to understand the mixed projection when ranks $2q,3q$ are adjacent in arbitrarily large registers. For example, $q=4$ and four blocks of amplitudes $9,6,3,1$. When one side allows six or more qubits, Theorem 38.1 no longer yields a conclusion. In general, the eight amplitudes of a rank eight register are also not covered by the four-block formula. The two calculations share a derivation. No formal verification or priority claim is made.

<a name="s385"></a>

## 385. Adjacent drops with registers of unrestricted size

<a name="s385-01"></a>

### Abstract

Research on the minimization of the two-body second-order stabilizer Rényi entropy when the Schmidt amplitude is fixed. For adjacent ranks $2q,3q$, where $q$ is a power of two, this paper presents two amplitude ranges and one mixed range that do not depend on the register dimension. It is allowed to continue hierarchical decomposition at lower ranks, as well as any number of adjacent reductions that satisfy the conditions. The approach is to combine the planar terms and the deficits of the six-, seven-, and eight-point terms, and handle the cases with no smaller truncation and exactly one smaller truncation separately. The colors corresponding to the remaining degrees of freedom are retained in the counting, and only edge equations independent of the dimension are used. Another inequality for triple quantum convolution is provided to determine how much deficit remains after a projection is relaxed to one and a half times its rank.

<a name="s385-02"></a>

### Definitions

The dimensions $d_A,d_B$ are both powers of two. Take $\mathcal P_d$ to be all Hermitian Pauli tensor products of $I,X,Y,Z$, one representative per label. Let $\psi$ be a normalized bipartite pure state with nonincreasing Schmidt amplitudes $\mu_0,\mu_1,\ldots$ and rank $R\le\min(d_A,d_B)$, padding with zeros after the positive amplitudes. Write

$$
F_2(\psi)=\frac{1}{d_A d_B}\sum_{V\in\mathcal P_{d_A},\ W\in\mathcal P_{d_B}}
   |\langle\psi|V\otimes W|\psi\rangle|^4,\qquad M_2=-\log_2 F_2 .
 \tag{AM1}
$$

Take $\phi_\mu=\sum_{j<R}\mu_j|j,j\rangle$, and assign it a binary integer index. $\Delta_j=\mu_{j-1}-\mu_j$: the set of spectral drops is $\mathcal S=\{j\ge1:\Delta_j>0\}$, including the last descent $R$. The unitary representation of Clifford transforms preserves the unitary properties of the Pauli group.

<a name="s385-03"></a>

### Theorem 41.1 (Four blocks and earlier spectral drops)

Let $q$ be a power of two, $3q\in\mathcal S$. Other allowed points of descent are any power of two not exceeding $q$ and $2q,4q,8q,\ldots$. Denote

$$
z=\Delta_{3q},\qquad b=\Delta_{2q}/z,\qquad
 e=\mu_{3q}/z=\sum_{j>3q}\Delta_j/z .
 \tag{AM2}
$$

At least one of the following conditions must be satisfied.

- $b\ge9/10$.

- $e\ge9/8$.

- $e\ge3/5$, and $b\ge2/3$ or $\mathcal S\cap[1,q]=\varnothing$. The $e$ condition in the third clause applies to both branches.

Then, for all complex unitary transformations on the given spectrum,

$$
\max F_2=F_2(\phi_\mu)
 =\sum_{f:\mathbb F_2^3\to\mathbb F_2^h\ \mathrm{affine}}
       \prod_{v\in\mathbb F_2^3}\mu_{f(v)},\qquad
 \min M_2=-\log_2 F_2(\phi_\mu).
 \tag{AM3}
$$

Take any $2^h\ge R$, and the sum includes degenerate affine maps. The optimal state is precisely $\phi_\mu$ obtained via the Clifford unitary on both sides and any overall phase. The conclusion does not require the number of auxiliary qubits to be equal or to have a limit.

For the four-block spectrum $(a_0^{[q]},a_1^{[q]},a_2^{[q]},a_3^{[q]})$, the square brackets in the power positions indicate the number of repetitions. Here, $z=a_2-a_3$: the first one becomes $10(a_1-a_2)\ge9(a_2-a_3)$, and the second one becomes $17a_3\ge9a_2$. The larger amplitude $a_0$ only needs to satisfy the original ordering conditions. For example, the issue $q=4$ regarding [Section 366](proof.md#s366) and the relative amplitude $9,6,3,1$ is resolved by the first item, including cases where there are six or more qubits on each side.

<a name="s385-04"></a>

### Theorem 41.2 (Multilayer Version)

Each nondyadic drop $r$ satisfies one of the following two types of conditions, allowing different types of layers to be selected.

- Take the smallest power of two greater than $r$, $D$. $q=D-r$ is a power of two, and all earlier spectral drops are no greater than $q$. This is the spacing condition in [Section 345](proof.md#s345).

- $r=3q$, $q$ are powers of two. All earlier turning points are no greater than $q$ or equal to $2q$, and when computed using (AM2), they satisfy one of the three conditions in Theorem 41.1.

Then (AM3) and all equalities remain valid. If both types are available, the first type is chosen as a fixed option. In particular, $1,2,3,4,8,12,16$ serves as a spectral drop, and the spectral condition where all differences are equal is applied to the second type at $3,12$. This category also allows for nondyadic drops that satisfy the relevant conditions before $3q$. This paper does not require any of the numerical thresholds in the inequalities to be optimal.

<a name="s386"></a>

## 386. Enlarging a projection to three halves of its rank

<a name="s386-00"></a>

For the four matrices, follow the form in [Section 374](proof.md#s374) $\Phi(A,B,C,D)=d^{-1}\sum_W\operatorname{tr}(AW)\operatorname{tr}(BW)\operatorname{tr}(CW)\operatorname{tr}(DW)$. The stabilizer code is a specified joint eigenspace of several commuting Pauli matrices.

<a name="s386-01"></a>

### Theorem 41.3 (Convolution deficit)

Let $p$ be a power of two greater than or equal to 2, $d$ be a power of two, and $B\preceq P$ be a projection of rank $p,3p/2$. Then

$$
1-\frac{\Phi(B,B,B,P)}{p^3}
 \ \ge\ \frac15\left(1-\frac{\Phi(B,B,B,B)}{p^3}\right).
 \tag{AM4}
$$

Equality holds precisely when $B$ is a stabilizer code projection. In particular, if the triple self-convolution (according to the transposed convention) has its entire support in a one-and-a-half-rank subspace containing $B$, then $B$ is already a stabilizer code projection. Taking $p=2q$ yields $5\Phi(B,B,B,P)-\Phi(B,B,B,B)\le32q^3$.

<a name="s386-02"></a>

### Step 1

Set $k=d/p,\ X_i=\operatorname{tr}(BW_i)/p,\ Y_i=\operatorname{tr}(PW_i)/p$, and the inner product of the coefficient vector is $\langle x,y\rangle=k^{-1}\sum_i x_i y_i$. By Pauli orthogonality,

$$
\|X\|^2=1,\quad\|Y\|^2=3/2,\quad
 \langle X,Y\rangle=1,\quad E=\langle X^3,X\rangle,\quad T=\langle X^3,Y\rangle .
$$

Here, the powers are taken per component. $E,T$ are the normalized fourth moments appearing on the right and left sides of (AM4), respectively. $Y-X$ and $X$ are orthogonal.

$$
T\le E+\sqrt{\tfrac12(\langle X^3,X^3\rangle-E^2)} .
 \tag{AM5}
$$

Let $H$ be the group generated by the labels of $|X_i|>1/\sqrt2$. The sum of squares of the two anticommutations is at most 1, hence the group is commutative. Set $g=|H|/k$, perform a joint measurement on $H$, and the distribution of $B/p$ is $a$. Let $x=\max a_j$, take $a_0=x$, and

$$
C=\sum_j a_j^2,\qquad J=\sum_j (a*a)_j^2,\qquad
 k^{-1}\sum_{i\in H} X_i^4=gJ ,
 \tag{AM6}
$$

Here, $*$ represents the XOR convolution. The rank of the joint eigenspace is $p/g$, hence $gx\le1$. These formulas can also be directly derived from the character orthogonality in [Section 376](proof.md#s376).

If $gJ\le1/2$, in $H$ use $X_i^6\le X_i^4$, and outside it use $X_i^6\le X_i^4/2$, then obtain $\langle X^3,X^3\rangle\le E/2+1/4$.

$$
\frac{16}{25}(1-E)^2-\frac12(E/2+1/4-E^2)
   =\frac{228E^2-306E+103}{200}>0
$$

And $E\le1$ yields $T<E+4(1-E)/5$. The discriminant of the quadratic polynomial in the above equation is negative.

<a name="s386-03"></a>

### Step 2

Prove that $gJ>1/2$ must imply $g=1,\ x>39/50$. If $g\le1/2$, then $J\le1$ suffices. Any two distinct labels are distinguished by at least one generating element, and the total mass on the smaller side is at most $(1-1/\sqrt2)/2<147/1000$. Therefore, all non-maximal terms are at most $w=\min(x,147/1000)$. For any non-zero translation $j$, using the distinguishing $0,j$ generating element, the mass is divided into two halves according to this generating element. For each pair of cross sides, the partner mass is at most $x$, so $(a*a)_j\le2x\cdot147/1000$, and there is also $(a*a)_j\le x$. Therefore

$$
C\le x^2+(1-x)w,\qquad
 J\le C^2+(294/1000)x(1-C).
 \tag{AM7}
$$

If $g=1$ and $x\le39/50$, then $C\le0.64074$. In (AM7), first scale $x$ to $0.78$, and then take the endpoints of $C$, both of which are less than $1/2$.

If $g\ge2$, then $x\le1/2$. At $x\le0.147$, $g\le1/x,\ C\le x$ yields $gJ\le x+0.294<1/2$. On $0.147\le x\le1/2$, write $C_*=x^2+(1-x)0.147$. For $C$, use $0,C_*$. At the latter endpoint,

$$
gJ\le C_*^2/x+0.294(1-C_*)
 \le \max\{0.147,\ 2(0.3235)^2\}+0.294(1-0.147)<1/2 .
$$

$C_*$ increases with $x$, and $C_*^2/x$ is convex. The latter can be derived from $(u,v)\mapsto u^2/v$ being jointly convex on $v>0$ and increasing with $u$ at $u\ge0$. $g$ is the ratio of powers of two, so only this case remains.

<a name="s387"></a>

## 387. Estimates inside and outside a large measurement block

<a name="s387-00"></a>

Now let $g=1,\ x=1-t,\ 0\le t\le11/50$. Let $a'$ be the vector after clearing the zero coordinate of $a$. Let $z_0=\|a'\|_2\le t$. Denote $P/p$ as the mass during the same measurement, $b$, and the total mass as $3/2$. The zero mass block is $b_0=1-u$. Due to $B\preceq P$, and each block has rank $p$, there is $0\le u\le t$. The remaining mass vectors are $b'$, denoted as $v=\|b'\|_2\le1/2+u$. Here, $\|\cdot\|_2$ represents the ordinary Euclidean norm.

<a name="s387-01"></a>

### Exterior term

There is $X_i^2\le L$ outside $H$, where $L$ can be $1/2$ or $4tx$. The former is defined, while the latter has two cases. If $W_i$ does not flip the measurement labels, the trace on each measurement block is zero, because it is orthogonal to the Pauli expansion of the block projection. On the main block, $B$'s compression is replaced by an identity matrix, hence $|X_i|\le2t$. If the label is flipped, then there is $|X_i|\le2\sqrt{tx}$ from the block proof in [Section 368](proof.md#s368) (AK4).

Outside $H$, $X_i^2$ is written as $L/2$ plus terms up to $L/2$ of absolute value. $X,Y$ is limited such that the inner product at $H$ is $x(1-u)+a'\cdot b'$, and the squared norms of the two are respectively $x^2+z_0^2$ and $(1-u)^2+v^2$. By Cauchy–Schwarz and the geometric mean of two numbers is no greater than the arithmetic mean, the external contribution to $T$ is at most

$$
\frac L2\left[1-x(1-u)-a'\cdot b'
 +\frac{1-x^2-z_0^2+3/2-(1-u)^2-v^2}{2}\right].
 \tag{AM8}
$$

<a name="s387-02"></a>

### Interior term

$H$’s contribution is $(a*a*a)\cdot b$. Expand $a=x\delta_0+a'$. $a'*a'$’s zero coordinate is $z_0^2$, and the sum of the remaining coordinates is $t^2-z_0^2$. The maximum zero coordinate for the triple $a'$ convolution is $t(t^2-z_0^2)$, and its total sum is $t^3$. Therefore, the internal contribution is at most

$$
(x^3+3xz_0^2+t(t^2-z_0^2))(1-u)+3x^2 a'\cdot b'
   +[3x(t^2-z_0^2)+t^3](1/2+u).
 \tag{AM9}
$$

There is also $E\ge J\ge x^4+6x^2z_0^2+z_0^4$. In $a*a$, the zero coordinate is retained as $x^2+z_0^2$, while the remaining coordinates are retained as $2xa'$.

<a name="s387-03"></a>

### Polynomial Test

After adding (AM8) and (AM9), replacing $a'\cdot b'$ with $z_0v$ yields the upper bound $R$, due to $3x^2-L/2>0$. Just prove it.

$$
1-R-\tfrac15(1-x^4-6x^2z_0^2-z_0^4)>0\quad(t>0).
 \tag{AM10}
$$

Let $u=th,\ z_0=tj,\ v=(1/2+u)m$, then $h,j,m\in[0,1]$. Select $L$ according to the table, and affine map the interval of $t$ to $[0,1]$, while the remaining variables remain unchanged. The polynomial in the first row is zero everywhere on $t=0$. Divide by $t$ first.

| $t$ Interval | $L$ | The upper limit of the number of $t,h,j,m$ s | Bernstein coefficient count | Smallest coefficient |
| --- | --- | --- | --- | --- |
| $[0,3/20]$ | $4tx$ | $3,2,4,2$ | 180 | $633/20000$ |
| $[3/20,11/50]$ | $1/2$ | $4,2,4,2$ | 225 | $8688/1953125$ |

Appendix AM1 calculates these coefficients using rational interpolation. When the single-variable degree is $n$, the nodes $i/(n+1)$ and $1\le i\le n+1$ are used to avoid division by zero in the first segment. For multi-variable cases, the product of axis transformations is used. Since the Bernstein basis is non-negative and its sum equals 1, the strictly positive minimum values in the table prove (AM10). When $t=0$, $B$ represent the projection of the rank $p$ code, $E=T=1$. Conversely, each given code projection has $E=1$, and also $E\le T\le1$. Combining with [Section 386](proof.md#s386) yields Theorem 41.3. $\square$

<a name="s388"></a>

## 388. Terms that must be combined in the truncation expansion

<a name="s388-00"></a>

Use the cube $\Omega=\mathbb F_2^3$ in [Sections 312](proof.md#s312) and 357. Let

$$
|\mathcal A_d\rangle=\sum_{f\ {\rm affine}}\bigotimes_{v\in\Omega}|f(v)\rangle,\qquad
 \mathcal B_d((L_v))=\langle\mathcal A_d|\bigotimes_v L_v|\mathcal A_d\rangle .
 \tag{AM11}
$$

$f$ The range is $\mathbb F_2^{\log_2 d}$. The exponent $[v]$ indicates the matrix being conjugated term by term on a pre-defined surface, while the other side remains unchanged.

<a name="s388-01"></a>

### Bipod to unilateral

The coefficient matrix is written as $\sum_j\Delta_j T_j$, $T_j=U_j V_j^\dagger$, where $U_j,V_j$ is the first $j$ columns of the singular vectors on both sides. Vectorization of $d^{-1}\sum_W W^{\otimes4}$ yields the vector of (AM11). After expanding (AM1), each threshold is assigned a weight of $\mathbf j=(j_v)_v$ with a weight of $\prod_v\Delta_{j_v}$. The real part of its matrix element is at most the arithmetic mean of $\mathcal B_d((P_{j_v}^{[v]}))$ on both sides, according to Cauchy–Schwarz, where $P_j$ corresponds to $U_jU_j^\dagger,V_jV_j^\dagger$. The ordered matrix element is the number of mappings satisfying $f(v)<j_v$. For a detailed derivation, see [Section 312](proof.md#s312). Below, the weighted sum on one side is compared.

Four affine-independent positions are referred to as an information set. The values of these positions are required to uniquely determine the entire mapping, and the complement also possesses this property. Therefore, when four inputs of a given information set are preserved and the rest are unit matrices, the result is the product of four traces. If one plane and one external point are preserved, the result is the $\Phi$ product of the plane’s four inputs with the trace of the external point. There are always an even number of conjugate positions in the plane, hence $\Phi$ uses non-conjugate inputs. Each semipositive factor can be monotonically amplified. These facts apply to any auxiliary bit.

<a name="s388-02"></a>

### Group the second type of spectral drops

Fixing Theorem 41.2, Class $r=3q$, take $B=P_{2q},\ P=P_r$. Normalized according to (AM2), the weighted operator for threshold $2q,3q$ is

$$
U=P+bB,\qquad \operatorname{tr}U=q(3+2b).
$$

Positions where the threshold does not exceed $r$ are called restricted points, and those where the threshold does not exceed $q$ are called small points. All assignments that satisfy the following two conditions are grouped together.

- The small point $p$ is 0 or 1. $p$ used later in this section specifically refers to this value.

- The restricted number of points $n$ is at least 5, or $n=4$ and the four points are coplanar.

There may be no $3q$ itself, which allows all restricted points to be expanded using the same $U$. If there is a small point, first fix its actual rank $j\le q$, set $A=qP_j/j$, and then $\operatorname{tr}A=q$. This point can be translated to the origin, with $A$ serving as the fixed input, and $U$ or higher thresholds applied to the other seven points. Translation may swap the two faces, while global complex conjugate does not change the matrix elements of real positive operators. Without minima, the common coefficients are extracted $z^8q^4$. With minima, they are extracted by summing over eight positions $8z^7\Delta_j(j/q)q^4$.

Any larger practical threshold is a multiple of $4q$. For larger non-power-of-two drop points, this is because the deleted block size is at least a power-of-two of $3q$. Another allowed earlier rank is a power-of-two, which cannot equal $3q$. Powers-of-two greater than $3q$ certainly satisfy the condition. Therefore, at $n\ge5$, all larger thresholds can be scaled to the identity matrix, and the sorting count remains unchanged. The five points always form a cube, and the labels are still less than $4q$. After summing the external ranks, the factor $e^{8-n}$ is obtained.

<a name="s388-03"></a>

### Four and Five Points

When the four points are coplanar, the minimum threshold $\ell$ is retained outside the plane, while the other three are scaled to unit matrices. This operation is lossless under the ordering state, as the difference between external labels is less than $4q$ and all external thresholds are multiples of $4q$. The ordering difference for planar terms is non-negative, as shown in the following section. Due to $\ell/q\ge4$, this factor can be taken as 4 when computing the lower bound. Among the five points, there is a single planar point, and the remaining point contributes only its trace. When there are no small points, there are 14 planes and 56 five-point sets. When small points exist, there are 7 planes passing through the origin, and the five-point sets are divided into 28 sets with the origin on the plane and 7 sets with the origin outside the plane. The following will compare these contributions together with the differences between six and eight points.

<a name="s389"></a>

## 389. Dimension-independent marginals

<a name="s389-00"></a>

Three colors were measured at $8-p$ unstabilized positions.

$$
E_0=B,\qquad E_1=P-B,\qquad E_2=I-P .
$$

The non-negative mass of each character $w$ is denoted as $X_w=q^{-4}\mathcal B_d((E_{w_v}^{[v]}))$. If $p=1$, then the origin is represented by $A^{[0]}$. The third color has no upper bound on rank. Only colors 0 and 1 are specified below. The sum of unspecified positions is an identity matrix. Thus, even equations involving the plane do not require the introduction of $d/q$.

<a name="s389-01"></a>

### Information set

Assign the color for the remaining positions on each information set with a fixed position (if any). If there are $h$ colors of 1, then the edge mass is $2^{4-p-h}$. The number $I_h(w)$ of information sets that meet this requirement per character is determined.

$$
\sum_w X_w I_h(w)=(56/2^p)\binom{4-p}{h}2^{4-p-h},
 \quad 0\le h\le4-p .
 \tag{AM12}
$$

<a name="s389-02"></a>

### Plane

Let $a=0$ be 1, and $a\le p$. Denote $F_a(h)$ as the value of $\Phi/q^3$ below. Place $a$ copies of $A$, and in the remaining $4-a$ positions, there are $h$ $E_1$ and $4-a-h$ $E_0$. When $a=p$ occurs, count the ordered pairs of the plane with a fixed position (if any) and the outer point. The plane has been specified as above, the external points are colored $i\in\{0,1\}$, and the number of them is $L_{h,i}(w)$. Then

$$
\sum_w X_w (L_{h,0}(w)-2L_{h,1}(w))=0,\qquad
 F_p(h)=\frac{\sum_w X_w L_{h,1}(w)}
                  {(56/2^p)\binom{4-p}{h}} .
 \tag{AM13}
$$

When $p=1,\ a=0$, seven planes that do not pass through the origin are used to count only the faces that satisfy the color condition, denoted as $O_h(w)$. The origin is a point outside the face required, hence $F_0(h)=\sum_w X_w O_h(w)/(7\binom4h)$. All equations are directly obtained from the edge formulas in [Section 388](proof.md#s388).

Let $Q_a(j)$ be the normalized values of $a$ $A$ objects, $j$ $B$ objects, and $4-a-j$ $P$ objects on the plane.

$$
Q_a(j)=\sum_{h=0}^{4-a-j}\binom{4-a-j}h F_a(h),\qquad
 F_a(h)+F_a(h+1)\le 2^{3-a-h}.
 \tag{AM14}
$$

The latter formula is used in $0\le h<4-a$. One entry in $E_0+E_1=P$ can be scaled to an identity matrix. The individual upper bounds also include

$$
\begin{aligned}
 (Q_0(0),\ldots,Q_0(4))&\le(21,14,10,8,8),\\
 (Q_1(0),\ldots,Q_1(3))&\le(7,5,4,4),\\
 5Q_0(3)-Q_0(4)&\le32 .
 \end{aligned}
 \tag{AM15}
$$

Here and below, $p=0$ is represented by the plane form with subscript 0 only. The upper bound involving at least three $P$ s comes from [Section 336](proof.md#s336) (AH2). The upper bound involving two $P$ s and $B$ s comes from Theorem 40.1, with states designated as $B/(2q)$ or $A/q$. The remaining planes use the three-trail upper bound. The last line is Theorem 41.3. The first and second upper bounds on all $Q_a(j)$ are achieved at the initial stage, and the last row also attains equality. In particular, the ordering difference of any combination of non-negative amplitude differences on the plane is non-negative.

<a name="s389-03"></a>

### Six to eight points

Let $H_p(n,j)$ be the normalized value for $n$ restricted points using $p$ fixed inputs $A$, $j$ $B$ and $n-p-j$ $P$. The remaining positions are unit matrices. The normalized factor is $q^4$. If a character contains $a_0,a_1$ colors of 0 and 1, then

$$
H_p(n,j)=\sum_w X_w
 \frac{\binom{a_0}{j}\binom{a_0+a_1-j}{n-p-j}}
      {\binom{8-p}{n-p}\binom{n-p}{j}}.
 \tag{AM16}
$$

Set the value to zero when the number of choices is insufficient. Add the upper bound as

$$
H_0(6,0)\le51,\quad H_0(6,1)\le34,\quad
 H_0(7,0),H_0(8,0)\le45,\quad H_1(6,0)\le17.
 \tag{AM17}
$$

When using entirely $P$, this is Theorem 34.2, [Section 313](proof.md#s313). When one of the six points has a special input, apply $Z_5\le17/27$ from Lemma 37.2, [Section 346](proof.md#s346), and specify $B/(2q)$ or $A/q$ accordingly. This is the relevant single-point bound used in (AM17). All constants in the formula correspond to the corresponding order values.

<a name="s390"></a>

## 390. A weighted comparison at four cardinalities

<a name="s390-00"></a>

The values of the initial permutation are denoted by asterisks below. In the sorted state, if a dot has an actual rank of $j\le q$, after normalization according to [Section 388](proof.md#s388), the block number of that dot is set to zero. Since any affine assignment at a lower position in the direction is permissible, fixing the actual coordinates of a dot cancels out the originally chosen $j/q$. For the remaining positions, block numbers 0 and 1 correspond to color 0, block number 2 corresponds to color 1, and block number 3 corresponds to color 2. The asterisk values for (AM16) only need to be enumerated up to the affine mappings in $\mathbb F_2^2$. There are 256 cases without a fixed point, and 64 cases with a fixed point.

Place

$$
L_a(b)=\sum_{j=0}^{4-a}\binom{4-a}{j}b^j Q_a(j),\qquad
 V_p(n,b)=\sum_{j=0}^{n-p}\binom{n-p}j b^j H_p(n,j).
$$

According to [Section 388](proof.md#s388), the normalized ranking difference for each group is at least $G_p^*-G_p$, where

$$
\begin{aligned}
 G_0&=\sum_{n=6}^8\binom8n e^{8-n}V_0(n,b)
         +56e^3(3+2b+e)L_0(b),\\
 G_1&=\sum_{n=6}^8\binom7{n-1} e^{8-n}V_1(n,b)
         +7e^3\big[L_0(b)+4(3+2b+e)L_1(b)\big].
 \end{aligned}
 \tag{AM18}
$$

For example, $G_1$’s $7e^3 L_0$ comes from a set of five points outside the plane, $28e^3(3+2b)L_1$ corresponds to the case where the origin lies within the plane, and $28e^4 L_1$ is the lower bound for the minimal rank outside the plane. There is no replacement of seven or eight points with six points merely because the number of points is smaller than six.

<a name="s390-01"></a>

### Lemma 41.4 (Finite Comparison)

Using only $X_w\ge0$ and (AM12)–(AM17), the following conclusion can be derived.

- If $b\ge9/10$ or $e\ge3/5$, then

$$
G_0^*-G_0\ \ge\
 \frac{45-H_0(8,0)+b^8[16-H_0(8,8)]}{1000}.
 \tag{AM19}
$$

- If $b\ge9/10$, or $e\ge9/8$, or both $b\ge2/3,\ e\ge3/5$, then

$$
G_1^*-G_1\ge0 .
 \tag{AM20}
$$

The two differences retained at the right end are each non-negative. The second uses the upper bound of the four traces of any information set. Hence the lemma provides all amplitude conditions in [Section 385](proof.md#s385), and no equalization of small point groups forces $H_0(8,0)=45$. If $b>0$ also forces $H_0(8,8)=16$. Only when actual small points exist is (AM20) required.

<a name="s391"></a>

## 391. Verifying the integer certificates

<a name="s391-01"></a>

### Parameter interval

Verify the sorting upper bound of $1000G_p$. For $p=0$, first subtract the corresponding $H_0(8,0)+b^8 H_0(8,8)$ from the left and right sides respectively. The resulting target pairs $b,e$ have at most $8-p,4$ occurrences each. The table below shows the used coverings, with all endpoints included. The last column in each row represents the number of non-zero coefficient targets.

| $p$ | $b$ | $e$ | Number of certificates |
| --- | --- | --- | --- |
| 0 | $[9/10,\infty)$ | $[0,1/5]$ | 45 |
| 0 | $[9/10,\infty)$ | $[1/5,\infty)$ | 35 |
| 0 | $[0,1/2]$ | $[3/5,\infty)$ | 45 |
| 0 | $[1/2,9/10]$ | $[3/5,\infty)$ | 45 |
| 1 | $[9/10,\infty)$ | $[0,\infty)$ | 30 |
| 1 | $[2/3,9/10]$ | $[3/5,\infty)$ | 40 |
| 1 | $[0,1/4]$ | $[9/8,\infty)$ | 40 |
| 1 | $[1/4,2/3]$ | $[9/8,\infty)$ | 40 |

The ends of an interval are denoted as $a/c,d/f$, and the infinite end is denoted as $(1,0)$. The variable with a maximum exponent of $m$ is replaced by $(a+ds)/(c+fs)$, and multiplied by $(c+fs)^m$. Thus, the $j$ th power corresponds to

$$
(a+ds)^j(c+fs)^{m-j}.
 \tag{AM21}
$$

Perform this substitution for both axes separately. Just compare the linear objective at each power of the two new non-negative variables. The finite right endpoint is included due to continuity. Here, a sufficient set of conditions is used. It is not required that the inequalities at different powers be the necessary condition for the original comparison.

<a name="s391-02"></a>

### Matrix rows

The last coordinate in each row represents the upper bound or the right-hand side of an equation, while the remaining coordinates represent the coefficients of the characters. Multiply by 3360 uniformly to make the base matrix an integer. The equations are in order: (AM12) and (AM13), with $h$ in ascending order. The upper bound rows consist of the sum of (AM14) and (AM15) for the first two rows, (AM17) for those belonging to the current $p$, and (AM15) for the last row. In the first two categories, first in non-increasing order according to $a$, then in ascending order of subscript. For $p=0$, only $a=0$ is selected. For $p=0$, there are 10 equations and 14 upper bounds. For $p=1$, there are 8 equations and 18 upper bounds. The row numbers start from zero.

If the positions of colors zero and one together with the fixed point fail to span the cube, all rows have zero coefficient on that word. Group the other words under affine relabeling of the cube, fixing the origin when $p=1$. The rows and objective are invariant. No invariance of $X_w$ is required. Choosing a base point and three independent directions gives 1,344 transformations, or 168 with the origin fixed. There are 45 and 50 retained orbits, respectively.

<a name="s391-03"></a>

### Certificate

For each non-zero target generated by (AM21), divide all integers including the right-hand side by their greatest common divisor. Denote the coefficient of the word factor as $c_w$, and the right-hand side as $c_*$. Let $M_{iw},r_i$ be the rows and the right-hand side of the above matrix. Appendix AM2 stores the positive denominator $d_0$ and signed integer multipliers $u_i$. The multipliers in the upper bound rows must be non-negative, while those not listed are zero. The program checks

$$
\sum_i u_i M_{iw}\ge d_0 c_w\quad(\text{ each word orbit }),\qquad
 \sum_i u_i r_i=d_0 c_* .
 \tag{AM22}
$$

After multiplying the total mass of the orbit by the first formula and summing up, and then using the equations or upper bounds in each row, the required comparison can be obtained. Both cases are proven through 7650 and 7500 integer inequalities, as well as 170 and 150 right-hand equations. [Section 390](proof.md#s390) is established based on this.

The search for the certificate involves using linear programming to select candidate multipliers and equalizing positions, then using rational elimination to compute the multipliers. Finally, only (AM22) needs to be verified. The maximum absolute value of the largest multiplier is 2697117034365022080. When reading these rational entries, integer precision must be maintained. The appendix uses Python arbitrary-precision integers.

<a name="s392"></a>

## 392. Disjointness of the groups and the remaining permutations

<a name="s392-01"></a>

### First, check the grouping

Groups for each layer of the second type using [Section 388](proof.md#s388). For the $r=3q$ layer in the first type, use the merging method in [Section 346](proof.md#s346): fix all higher thresholds and their positions, set the remaining seven or eight points to zero, one, or two small points, and the rest to $r$. These two groups have no overlap. If $r_1<r_2$ consists of two non-power-down points, then $r_1\le q_2$ is used, since $2q_2$, which can appear additionally, is a power. Therefore, any group in the lower layer has at least four small dots in the higher layer, exceeding the grouping range of that layer. Within each layer, it is divided according to position, fixed small ranks, or their sum, as previously described.

The first type of merging still applies. The higher threshold can be magnified to unit matrices, because the labels at seven or eight restricted points are less than $4q$. The smallest rank of the first type is at most $q$, so the translation in [Section 346](proof.md#s346) (AI4) and the quadratic comparison in (AI5) remain unchanged. By Lemma 37.2, this set can either be compared term by term or strictly lose when small points are available. If there is no earlier drop point, it can be treated entirely using $r$ in accordance with Theorem 34.2.

<a name="s392-02"></a>

### Induction of Remaining Permutations

For a threshold assignment outside the groups, compare its one-sided bound with the count of sorted maps. Treat unrestricted positions as having full rank. If all ranks are powers of two, proceed by increasing rank, choosing positions whose augmented vectors $(1,v)$ are linearly independent until four positions have been chosen. Skipped labels are affine combinations of earlier labels, and dyadic initial segments are closed under those operations. Thus the product of four traces is exact. Otherwise choose the largest non-dyadic rank $r=D-q$ present. Here all larger residual thresholds are at least powers of two of $D$. The positions where the threshold does not exceed $q$ are called small points.

If the small points form a full cube, all larger thresholds can be removed, and the sorting count remains unchanged. The process is recursively applied to smaller non-power-of-two values. If the small points form a plane, only one position with the minimum threshold outside the plane is retained. The remaining non-small thresholds inside the plane can be removed, as well as the remaining positions outside the plane. Since all values inside the plane are less than $q$, the translation amount is less than $q$, and all thresholds outside the plane are multiples of $q$. Thus, only the planar values at the four positions inside the plane need to be compared, and then multiplied by the trace of the remaining external points. In-plane comparison is equivalent to comparing after taking the entire surface to an identity matrix, then dividing by $d$. This also applies recursively to smaller nondyadic cutoffs. Since three points must form a plane, all cases involving at least three small points have been covered above.

In this recursion, the thresholds that are removed are higher than those retained. If the threshold is lowered to a certain level and the grouping specified in [Section 388](proof.md#s388) is triggered, the restricted positions of that layer in the original arrangement are exactly the same as those of the small points, and they should have been grouped accordingly. If the first type of grouping involving seven or eight points is triggered, the same applies: only the higher threshold needs to be restored. Therefore, the recursion does not introduce unprocessed merging conditions.

<a name="s392-03"></a>

### There are exactly two small dots

Along the difference between these two points, the remaining six positions are divided into three pairs, with the smaller threshold retained for each pair. During sorting, since the difference between the two small labels is less than $q$, removing the partner does not cause any loss. The three representatives are equal to or equal to one of the two small points. Thus, only the four-point planar expression containing this small point needs to be compared, multiplied by the trace of the other small point. Let the small rank on the surface be $a$, and the three representative ranks be $l_1\le l_2\le l_3$.

- If $l_3$ is a power of two, or $l_3=r$ and $l_2<r$, the former can be used with the closure property of $l_3$, while the latter relies on $l_2\le D/2$. All three bounds are exact.

- If $l_2=l_3=r$ and $l_1<r$, then only the second type of $l_1=2q$ is possible. $\sigma=P_a/a$ is specified by (AL2), and an upper bound $5a q^2$ is obtained. The initial segment holds with equality.

- If all three are $r$, use (AH2) in $r=3q$ and (AG3) in $D/q\ge8$ for the planar representation. During sorting, the small labels are placed at the beginning of each block to reach the corresponding upper bound.

<a name="s392-04"></a>

### At most one dot

If $r$ belongs to the second category, there cannot be five or more restricted points, nor can there be exactly four points coplanar. Otherwise they would have been grouped already. When the affine relation is absent, all restricted points are included, and the information set is supplemented by increasing large thresholds, with the four-trace upper bound taken as equal. If it belongs to the first category and there are no small points, the equal-rank projection bound in [Sections 312](proof.md#s312)–313 is used. When there is only one small point and $D/q\ge8$ occurs, the single-small-point argument in [Section 325](proof.md#s325) employs (AG3). When there is only a small point and $r=3q$, the seven and eight points are already grouped. The six point is used with $Z_5\le17/27$ from Lemma 37.2. The four and five points, as in [Section 388](proof.md#s388), use a point in the plane and outside the plane. Three instances use $P$ with (AH2), and four instances use (AH18). The information set branches remain valid. This concludes the induction.

Add up all the non-negative sorting differences, and then take the arithmetic mean of both sides of [Section 388](proof.md#s388) to obtain (AM3). The sorted state is taken as equal.

<a name="s393"></a>

## 393. Recovering optimizers from global equality

<a name="s393-01"></a>

### Truncated equal signs

In the comparison from the real part to the arithmetic mean on both sides, the difference for each permutation is non-negative, and the weights of the actual thresholds are all positive. Therefore, the overall equality makes these differences zero individually. The unilateral weighted comparisons on both sides must also yield equality. Consider first permutations where all eight thresholds equal the same actual rank $j$.

- If this arrangement belongs to the second category, then $j=3q$ or $j=2q$. [Section 390](proof.md#s390) (AM19) retains two non-negative differences, and the latter have strictly positive coefficients when $2q$ actually decreases. Thus, both corresponding flat projection values are set equal.

- If the seventh and eighth groups of the first category have earlier spectral drops, the branches that need to be strictly combined in Lemma 37.2 of [Section 346](proof.md#s346) will lead to a strict loss of the eighth group. Thus, only the branch with an upper bound per term can be taken. When there are no earlier spectral drops, the equal-rank boundary suffices.

- The arrangements of other identical thresholds are compared item by item in [Section 392](proof.md#s392), and thus are taken equal.

Thus for each actual $j$, the flat-spectrum value for $|T_j\rangle/\sqrt j$ attains the ordered optimum. In particular for $j=R$ use the bipartite stabilizer normal form at power-of-two rank and otherwise use the flat endpoint of Theorem 33.1 in [Section 299](proof.md#s299). As in [Section 326](proof.md#s326), local Cliffords and a global phase transform the largest truncation to the identity embedding between the first $R$ coordinates of the registers. Because $T_j=P_jT_R$, within this coordinate, only a family of nested projections need to be standardized simultaneously. The additional fixed zero position contributes a factor of 1 in the affine counting.

<a name="s393-02"></a>

### The relative position of the projection

The dyadic projection is a stabilizer code. Projections of other ranks are expressed by Theorem 34.2 as $P_r=\Pi_D-S_q$, where two codes are nested. Take the largest non-dyadic truncation. All larger truncations include $\Pi_D$, because the eigenspace of the non-standard logical Pauli matrix on $\Pi_D$ has only $D/2$ dimensions, and $r>D/2$. At the same time, standardize the larger size chains and these two codes, turning the removed $S_q$ into the last piece.

If an additional $2q$ truncation is present, it constitutes a signed logical Pauli in the $4q$ code space. This Pauli is a scalar when the blocks are removed, thus it cannot flip block indices or perform non-trivial actions on the free lower bits. Therefore, its positive half-space is precisely the union of two retained blocks. See [Section 364](proof.md#s364) for details.

If there is a truncation not exceeding $q$, take the maximum value $P_a$. Consider an arrangement where $a$ is assigned to two positions and $r$ to the remaining six positions. It does not enter the second type of grouping, and when entering the first type of combination, equal values are also restored term by term. The six diagonal positions make the row and column affine labels identical, hence the corresponding values are weighted by $(P_a)_{xx}(P_a)_{yy}$ and summed. Within the same $q$ block, $x,y$ preserves the magnification of the three pairs of partners, while across blocks it causes strict loss. Specifically, if one label $z$ in the block is removed, $w=z+x+y$ still retains some parts, and three representatives can be chosen $(w,x,w)$. However, the first partner is exactly $z$. One can first select representatives such that the sum of the three equals $x$. The number of choices after ignoring the partner is the same for all retained $x$, as seen in [Section 326](proof.md#s326). Therefore, the equality forces $P_a$ and all smaller truncations to reside within a common retention block.

The first type only requires sending the reserved block to the first block and fixing and removing the block. The second type allows arbitrary permutation of the three reserved blocks, thus enabling the $2q$ to be truncated and sent to the first two blocks simultaneously. The transformation used is an affine transformation on the block numbering positions, implemented by Clifford. Iteration occurs within the first block, and the projection of larger whole blocks remains unchanged. Each layer only requires the same threshold and equality with two small points as mentioned above. These still hold after removing the fixed high bits. The Clifford on the other side, after taking its conjugate, allows for the simultaneous arrangement of all $T_j$. The reverse transformation is maintained by the local Clifford (AM1). This proves theorems 41.1 and 41.2. $\square$

<a name="s394"></a>

## 394. Examples and two integer checks

<a name="s394-01"></a>

### Relative amplitudes

The following table shows each list divided by its own two-norm. In the first four rows, each item can also be repeated $q$ times with unchanged values. There are $q^4$ affine labels at lower positions, which exactly cancel out the change in amplitude normalization. Row 5 represents a specific spectrum in a family of rank-8 problems applicable to arbitrarily large registers. The last row contains two adjacent decreases.

| Relative amplitudes | Applicable Conditions | Maximum $F_2$ |
| --- | --- | --- |
| $9,6,3,1$ | $b=3/2$ | $177205645/260144641$ |
| $29,19,10,0$ | $b=9/10$ | $61604717/91964817$ |
| $34,21,17,9$ | $e=9/8$ | $1344608916235/2138549955703$ |
| $15,15,12,5$ | No small dots, $e=5/7$ | $102515279821/146812351921$ |
| $14,12,9,9,6,6,3,3$ | $q=2,\ b=1$ | $613510991/959570432$ |
| $7,6,5,4,3^{[4]},2^{[4]},1^{[4]}$ | $r=3,12$ All have $b=1$ | $5296339/9796423$ |

<a name="s394-02"></a>

### Independent implementation

Appendix AM3 lists the values of seven non-zero directions and the origin from the affine-independent four points, and these are summed directly. The cross-check procedure uses planes and their translations. The relative amplitudes are denoted as $\lambda$, $h_u(x)=\lambda_x\lambda_{x+u}$. The unnormalized result is

$$
\sum_{u,v}\Big(\sum_x h_u(x)h_u(x+v)\Big)^2.
 \tag{AM23}
$$

Since the four labels on one side can be taken as $x,x+v,y,y+v$, and the other side is obtained by the same translation $u$. This yields the same six fractions.

For (AM10), the cross-program directly expands the power basis. The individual $s^i$ is converted to $n$ Bernstein coefficients using $\binom ji/\binom ni$, and products are performed along each axis, yielding two positive lower bounds identical to those in [Section 387](proof.md#s387). For (AM22), it only reads the integer certificates in the appendix without invoking a solver for finding multipliers. The program uses seven non-zero linear functionals and their duals to generate planes. The number of information sets is calculated by subtracting the number of planes from the total number of quadruples. It lists all color words individually, and then combines them according to their occurrence frequency and the color of each plane. For the cube target, each factor $e+1+b,e+1,e$ in an unfixed position is multiplied together, retaining only the zero, first, and second-degree terms of $e$. The plane part is separately added according to (AM18). The sorting at the right end is recalculated from all affine mappings of the block labels.

| Fixed small point | Original word count | Number of certificates | The number of comparisons calculated by words | Among which strictly |
| --- | --- | --- | --- | --- |
| None | 6,561 | 170 | 1,115,370 | 599,808 |
| A | 2,187 | 150 | 328,050 | 213,034 |
| Total | 8,748 | 320 | 1,443,420 | 812,842 |

Each coefficient target must satisfy the right-hand equation and all word-by-word inequalities. The computational proof relies on AM1 and AM2, as well as the text-based derivation. The examples are used only for verification. Both programs depend on the same reduction to finite inequalities.

<a name="s395"></a>

## 395. A four-block test case and its resolution

> The four-block test case with amplitudes proportional to 9, 7, 5 and 0 is settled within this study. See [Section 396](proof.md#s396) and [Section 404](proof.md#s404).

<a name="s395-01"></a>

### The covered parts

Compared to [Section 356](proof.md#s356), the dimensions on both sides are no longer restricted within the amplitude range of this paper. Beyond the planar estimate, [Section 390](proof.md#s390) directly handles weighted sums involving six, seven, and eight points. [Section 359](proof.md#s359) indicates that some individual terms cannot be obtained solely through edge constraints, and this paper does not assume that these terms individually reach the sorting upper bound. Theorem 41.3 provides an additional operator constraint, while (AM19) retains the residual required for restoring flat truncation equality.

<a name="s395-02"></a>

### Parts that have not been covered yet

These criteria alone do not cover all four-block spectra on arbitrary registers. For example, $q=4$ and the relative amplitude $9,7,5,0$ include $b=2/5,\ e=0$. If the dimensions on both sides exceed $8q$, neither the amplitude criteria in [Section 356](proof.md#s356) nor the present local criteria settle this example. The separate concentration argument for this amplitude ratio should be distinguished from the local criteria. The optimal coefficient for (AM4) has also not been determined in this paper.

[Open Quantum Problems E27](references.md#r230) distinguishes arbitrary embeddings from small registers. At order two the rank-eight theorem is credited to Saturnboots. General rank nine remains open. Compared with Sierant preprint [R242](references.md#r242), Kang’s three-qubit register project [R237](references.md#r237), Xiao’s rank-7 material [R224](references.md#r224), Left to Solve rank-7 page [R205](references.md#r205), and Donahue’s counting bound project [R266](references.md#r266), the conditions in this paper apply to the adjacent spectral differences. General rank eight conclusions cannot be derived from a specific rank eight spectrum in the table. The Xiao repository description indicates the participation of Lean checks and Codex, and all its processes are not reconstructed in this paper. The status of these projects and peer review should be understood separately.

<a name="s395-03"></a>

### Interpolation and exactness

A quadratic interpolation error can tend to zero as the mesh decreases. An estimate for one fixed interval with positive length is not an equality statement at its interior points.

<a name="s396"></a>

## 396. An open set in rank eight and a four-block problem

> The open set of eight distinct amplitudes and the four-block statement are different results. Neither implies the unrestricted rank-eight conjecture.

<a name="s396-01"></a>

### Abstract

Fix the Schmidt amplitudes of a bipartite pure state and minimize order-two stabilizer Rényi entropy over its local unitary orbit. We exhibit a nonempty open set allowing eight distinct amplitudes with arbitrarily large registers on both sides. We also settle the four equal-length blocks with relative amplitudes $(9,7,5,0)$ from [Section 395](proof.md#s395) and a family of perturbations. The proof reduces to a positive semidefinite coefficient matrix and then uses joint measurement of Paulis with large expectations. For terms that flip measurement outcomes, we control the tail by the dimension of the image of an affine map. A sufficiently large fourth moment forces most of the mass into two parallel stabilizer codes. At rank eight, contributions from outside the codes are at most quadratic in the leakage probability. Compression inside the codes costs at least an explicit linear term. Every terminating decimal in the argument denotes an exact rational number.

<a name="s396-02"></a>

### Symbols

Both local dimensions $d_A,d_B$ are powers of two. Let $\mathcal P_d$ contain all Hermitian tensor products of $I,X,Y,Z$ with one representative for each label. For a bipartite vector with coefficient matrix $Z$ write

$$
F(Z)=\frac1{d_Ad_B}\sum_{V\in\mathcal P_{d_A},\,W\in\mathcal P_{d_B}}
   |\langle\psi_Z,V\otimes W\,\psi_Z\rangle|^4,\qquad
 |\psi_Z\rangle=\sum_{ij} Z_{ij}|i,j\rangle .
 \tag{AN1}
$$

This definition extends to unnormalized vectors and is homogeneous of degree eight in the amplitudes. For a unit vector the entropy is $M_2=-\log_2 F$. Given nonnegative, nonincreasing Schmidt amplitudes $\mu_i$ with sum of squares one, put $\phi_\mu=\sum_i\mu_i|i,i\rangle$, numbering coordinates by binary integers. Write $F_*=F(\phi_\mu)$ and let $\mathcal O_\mu$ be the orbit of $\phi_\mu$ under independent local Clifford unitaries and global phase. Distances are Euclidean distances between vectors. Clifford unitaries preserve the Pauli group under conjugation. A stabilizer code is a specified joint eigenspace of commuting Pauli operators.

Choose a power of two $q$. Rescale the amplitudes by $\mu_i=\lambda_i/\sqrt{155q}$ and pad with zeros, so that $\sum_i\lambda_i^2=155q$. Define

$$
a=q^{-1}\sum_{i<q}\lambda_i,\quad A=q^{-1}\sum_{i<2q}\lambda_i,\quad
 T=q^{-1}\sum_i\lambda_i,\quad L=q^{-1}\sum_{i<2q}\lambda_i^2 .
$$

Index spectral coordinates from zero. We impose the following spectral conditions.

$$
a\le9.02,\quad A\le16.02,\quad T\le21.04,\quad L\le131 .
 \tag{AN2}
$$

<a name="s396-03"></a>

### Theorem 42.1 (A rank-eight criterion in arbitrary dimensions)

Suppose all eight amplitudes are positive and (AN2) holds with $q=2$. Put $p_i=\mu_i^2$ and $V=\sum_i p_i^2$. In $\mathbb F_2^3$ sum over the 14 affine planes $J$ and write

$$
\begin{aligned}
 D(p)&=\sum_i p_i^4+14\sum_{i<j}p_i^2 p_j^2+
       168\sum_J\prod_{i\in J}p_i,\\
 F_*&=D(p)+1344\prod_i\mu_i .
 \end{aligned}
 \tag{AN3}
$$

Assume

$$
F_*\ge0.602,\qquad \min_i\partial_i D(p)\ge0.9+2.646V .
 \tag{AN4}
$$

Then in registers of arbitrary sizes on the two sides, every pure state with these amplitudes satisfies

$$
\max F=F_*,\qquad \min M_2=-\log_2 F_* .
 \tag{AN5}
$$

The optimizers are precisely $\mathcal O_\mu$. Under $F_*>0.602$ we also obtain the dimension-independent stability estimate of [Section 406](proof.md#s406). Counting affine cube maps by image dimension gives (AN3), as detailed in [Section 216](proof.md#s216) and below.

For instance, start with the eight relative amplitudes

$$
(910,890,720,680,510,490,5,2)
 \tag{AN6}
$$

and perturb each independently by any real number in $[-0.01,0.01]$. Normalize the resulting list. Throughout this closed box (AN2) and (AN4) hold strictly, as verified in [Section 406](proof.md#s406). Positive rescaling preserves the conclusion. Hence the set of normalized spectra covered by the theorem has nonempty relative interior.

<a name="s396-04"></a>

### Theorem 42.2 (Four blocks of equal length)

Before normalization, let $\lambda$ consist of the values $a,b,c,d$, each repeated consecutively $q$ times, with $a\ge b\ge c\ge d\ge0$ and $a^2+b^2+c^2+d^2=155$. The parameter $q$ may be any power of two. Assume (AN2) and

$$
F_*=\frac{\sum_i v_i^8+14\sum_{i<j}v_i^4v_j^4+168\prod_i v_i^2}{155^4}
 \ge 0.602,\qquad v=(a,b,c,d).
 \tag{AN7}
$$

Then (AN5) and the characterization of every optimizer still hold. We require no partial derivative bounds from (AN4). The dimension on each side need only accommodate the Schmidt rank.

In particular, for every $q$ the relative amplitudes $(9,7,5,0)$ satisfy

$$
\max F=\frac{348161101}{577200625}.
$$

For the relative amplitudes $(9,7,5,u)$ with $0\le u\le1/25$, use $\sqrt{155/(155+u^2)}$ to rescale the four values to our normalization. Condition (AN2) follows directly. Before rescaling, the numerator in (AN7) increases over $u=0$ by at least $168\cdot9^2\cdot7^2\cdot5^2 u^2$ and the denominator $(155+u^2)^4$ increases by at most $4\cdot156^3u^2$. The first coefficient is larger, giving the claim throughout the interval. For $q=4$ and two registers of dimension 64 this resolves the case singled out in [Section 395](proof.md#s395). At $q=2,\ u>0$ we obtain a further family of rank-eight examples.

<a name="s397"></a>

## 397. From local unitaries to concentration of measurement outcomes

<a name="s397-01"></a>

### Pairing

Let $Z=U\Lambda V^\dagger$, where $\Lambda=\operatorname{diag}(\mu_i)$, and the isometric frame on both sides is $U,V$. [Section 278](proof.md#s278) (AC6) or the Hilbert–Schmidt inequality for the four-dimensional tensor provides

$$
F(Z)\le\frac{F(U\Lambda U^\dagger)+F(V\Lambda V^\dagger)}2 .
 \tag{AN8}
$$

Specifically, take $K_R=R^{-1}\sum_{W\in\mathcal P_R}W^{\otimes4}$. Apply the corresponding frame compression of four times on both sides to obtain $K_R$, and then multiply by $(\Lambda^{\otimes4})^{1/2}$ on both sides. The trace inner product of the two resulting Hermitian matrices is on the left, and the average of the square of the norm is on the right. The transpose does not affect the Pauli four-fold sum.

Here, we will only discuss the positive semidefinite matrix $M$ of $R\times R$, whose spectrum is $\lambda$, and the normalization coefficient matrix is denoted as $N=M/\sqrt{155q}$. The matrix corresponding to $F(N)\ge0.602$ is referred to as the high fourth-order moment case discussed in this section. Below this value, all the inequalities required by the two theorems are strictly satisfied.

<a name="s397-02"></a>

### Theorem 42.3 (Concentration to two parallel codes)

Under the conditions of (AN2), $q^{-1}\sum_{i<q}\lambda_i^2\le115$ and the high fourth moments, even without assuming that $\lambda$ is constant within each block, there exists a stabilizer code projection $P$ of rank $4q$.

$$
\delta=1-\|PNP\|_{\rm F}^2<0.063 .
 \tag{AN9}
$$

It consists of two parallel codes of rank $2q$. The proof also provides a constraint on the four-point plane and the masses of its points. [Sections 398](proof.md#s398)–403 prove this theorem, and [Sections 404](proof.md#s404)–406 use it to handle two families of spectra respectively.

<a name="s397-03"></a>

### The standard form of measurement

For paired states, use the Pauli $W_i\otimes\overline{W_j}$ on both sides. Its expectation value $T_{ij}=\operatorname{tr}(NW_i NW_j)$ is real and symmetric, and it is the Gram matrix of $N^{1/2}W_iN^{1/2}$. The binary subspace $H$ is generated by all pairs of labels from $|T_{ij}|>1/\sqrt2$. They exchange pairwise, because the expectation squares of two anticommutation Hermitian Pauli operators on any state are at most 1. Let

$$
g=|H|/R^2 .
$$

It is the reciprocal of a power of two. Convert $H$ into $Z$ characters at the measurement points. Each coupled eigenspace has $1/g$ dimensions. The unmeasured systems are called logical systems. The measurement label distribution is written as $(p_s)$, and the most probable labels are set to zero. The following $p_s$ specifically refers to the measurement probability, used separately from the normalization spectrum in (AN3). Denote

$$
x=p_0,\quad t=1-x,\quad S=\sum_{s\ne0}p_s^2,\quad C=x^2+S,\qquad
 h=0.14645>\frac{1-1/\sqrt2}2 .
 \tag{AN10}
$$

Any non-zero point and zero point are distinguished by a certain large expectation generating element. The side with lower probability for this generating element has a mass less than $h$. As shown by the maximum value of the zero points, each $p_s$ is less than $h$ at $s\ne0$.

We use local forms of [Sections 290](proof.md#s290) and 305. Let $K$ be generated by the differences $i+j$ of pairs with large expectations. Applying the commutation condition to both $(i,j)$ and $(j,i)$ gives commutation within $K$. Since $T_{ii}T_{jj}\ge T_{ij}^2$ and $T_{ii},T_{jj}\ge0$, at least one diagonal label pair also has a large expectation. Consequently all $(i+j,0),(0,i+j)$ belong to $H$. There is a complete $K$ on each side, and any label on one side that lies within $H$ must also lie within $K$ according to the definition of difference.

Using the conjugate-local Clifford, $K$ is transformed into $Z$ on a fixed auxiliary site. After fixing an auxiliary label, the remaining one-sided dimension is denoted as $B$. The remaining generators, after removing the auxiliary site, form pairs with the same label. By dividing these labels into pairs $X,Z$ on one side, individual $Z$ positions, and unused positions, we obtain a Bell factor of dimension $m$, $j$ common label positions, and $u$ free positions on each side. Thus

$$
B=m2^{j+u},\qquad g=2^{-j-2u}.
 \tag{AN11}
$$

The rank of the coefficient matrix of the vectors in each joint space is at most $B$, and the multiplicity of non-zero singular values is a multiple of $m$. This is because the Bell factor is fixed, and the difference in the left and right labels of the common bits is also fixed.

Let $M'$ be the coefficient matrix obtained by projecting $M$ onto the joint space with maximum probability. This projection is the average of signed Pauli unitary operations, hence all Ky Fan norms are non-decreasing. In particular, $\|M'\|_* \le Tq$, where the asterisk denotes the kernel norm, $\|M'\|_{\rm F}^2=155qx$.

$$
B\le2q\Longrightarrow 155x\le L,\quad
 m\ge2q\Longrightarrow 155x\le\frac{16.02^2+5.02^2}{2},\quad
 m\ge4q\Longrightarrow155x\le\frac{21.04^2}{4}.
 \tag{AN12}
$$

The first item is based on the variation principle of the rank and the sum of squares of singular values. The second item groups the singular values into $2q$ equal groups, with the sum of each group divided by $q$ up to $16.02$, and the total up to $21.04$. The square sum is maximized when a group is fully filled. The third item can be grouped according to $4q$.

<a name="s398"></a>

## 398. Bounding the tail by the dimension of an affine image

<a name="s398-01"></a>

### Lemma 42.4 (The fourth moment of the tail measurement)

Take $0<t\le1/2$, and assume that $p_s\le r\le\min(t,h)$ holds for all $s\ne0$. Write $k=\min(r,2t/3)$, and define

$$
\begin{aligned}
 E_3&=t^3-3tS+2rS,\\
 E_4&=t^4-6t^2S+3S^2+(8tk-6k^2)S,\\
 R_3&=\min\{tS-S^2/t,\ 2r(ht-S),\ E_3\}.
 \end{aligned}
 \tag{AN13}
$$

Then

$$
F(N)\le g x^4+(8+6g)x^2 S+t^4+
      (24+4g)x R_3+\tfrac12(1-g)C+4\sqrt{x E_3 E_4}.
 \tag{AN14}
$$

When $g=1/2$, it is also possible to subtract from the right end.

$$
\tfrac12(1-C)\left(\sqrt{(x^2-1/2)_+}-t\right)_+^2 .
 \tag{AN15}
$$

This reinforcement method adopts the real vector form of the maximum label in $j=1,u=0$ in (AN11), as detailed in [Section 399](proof.md#s399).

<a name="s398-02"></a>

### Decomposition

In $H$'s standard coordinates, write $|\psi\rangle=\sum_s|s\rangle|v_s\rangle$, $\|v_s\|^2=p_s$, and logical dimension $m'=1/g$. Fix the Pauli flip of measurement positions $z$, average the phase characters, and sum the logical Pauli $Q$ divided by $m'$. Due to character orthogonality, its fourth moment contributes at most

$$
\sum_{s_1+s_2+s_3+s_4=0}\prod_{i=1}^4\sqrt{p_{s_i}p_{s_i+z}} .
 \tag{AN16}
$$

Indeed, phase averaging preserves the XOR zero quadruple. For each matrix element, Pauli orthogonality ensures

$\sum_Q|\langle v_{s+z},Qv_s\rangle|^2/m'=p_{s+z}p_s$, the sum of individual square matrices also cannot exceed this number. This can be derived using Hölder's inequality for four matrix elements. Equation (AN16) represents the sum of affine cubes: on one face, four labels are assigned. On the other face, they differ by $z$. The upper bound for the total $z$ sum is at most $(\sum_s p_s)^4$, since each of the four affine-independent vertices and their complements determines a mapping, and Cauchy–Schwarz can be applied to the two sets of amplitudes.

$z=0$ When this occurs, the actual contribution of the logical Pauli matrix taken as the identity matrix is $gJ$, where $J=\sum_{s_1+\cdots+s_4=0}\prod_i p_{s_i}$. The square of the expectation for each of the remaining logical Pauli matrices is at most $1/2$, and all large expectation labels are within $H$. According to Parseval, the normalized sum of squares of the unrotated part is exactly $C$, and the unit logical contribution is $gC$. Therefore, the four contributions of the remaining logic at most amount to $(1-g)C/2$.

<a name="s398-03"></a>

### Counting

Let $R$ be the sum of the product of probabilities of all non-zero ordered triples with XOR equal to zero. Initially, only mappings whose affine image contains zero are considered.

- The constant contribution is $g x^4$. When it is a line, each line has 14 surjections, and 6 satisfy $z=0$. The sum of the two contributions is at most $(8+6g)x^2 S$.

- When considering a zero-crossing plane, each plane has 168 surjections, among which 24 satisfy $z=0$. The other three non-zero points have 6 orders, thus contributing at most $(24+4g)xR$.

- When considering a three-dimensional linear space, each space has $8\cdot7\cdot6\cdot4=1344$ surjective maps, and $z\ne0$. Among the seven non-zero points in the space, 28 unordered linear bases can be selected, and the complement of each base consists of four points that are affine independent. Either the base or the complement of four points uniquely determines the original space. For each map, the same weight is distributed equally among 28 splits, and the Cauchy–Schwarz inequality holds across all maps, with a contribution of at most

$$
48\sqrt{x(E_3/6)(E_4/24)}=4\sqrt{xE_3E_4}.
$$

Here, the independence requirements of triples and the affine independence requirements of quadruples are ignored. In fact, the product of distinct ordered triples and quadruples with non-zero labels is $t^3-3tS+2s_3$ and $t^4-6t^2S+3S^2+8ts_3-6s_4$, where $s_j=\sum_{i\ne0}p_i^j$. The maximum value of $s_3\le rS$ and $8tu-6u^2$ on $[0,r]$ yields (AN13).

For the parts without zero, along with the corresponding parts in the non-inverted terms of the logical unit matrix, use (AN16) to sum only at the end, with the upper bound $t^4$. The non-unit logical non-inverted terms have been estimated entirely. For the estimation of $R$, set $\eta_0=0,\ \eta_s=p_s$ equal to $s\ne0$. There

$$
R=\sum_{s\ne0}\eta_s(\eta*\eta)_s,\quad
 (\eta*\eta)_s\le S-\eta_s^2,\qquad
 (\eta*\eta)_s\le 2r(h-\eta_s).
$$

In the first formula, the convolution is a XOR convolution. The first bound controls the paired mass products using the square mean, while the zeros and $s$ are excluded. The second bound uses a distinct $0,s$ large expectation generating function. Due to $x\ge1/2$, the small side contains $s$. After removing $s$, the mass is at most $h-\eta_s$. For each pair across the sides, the partner is at most $r$. Finally, using $s_3\ge S^2/t$ and $R\le E_3$, we obtain $R\le R_3$. This proves (AN14).

<a name="s399"></a>

## 399. Logical qubits and auxiliary blocks

<a name="s399-01"></a>

### Maximum label

Let $u=0$ be in (AN11). Let $i$ be the left auxiliary label, $v$ be the $j$ common positions labels, and $M_{iv,i'v'}$ be the $m$-dimensional block. The combined measurement results are given by the left and right auxiliary labels $i,i'$, the difference in common positions $w$, and the Bell labels $z$. Their probabilities are

$$
\frac{1}{155qm}\sum_v\left|\operatorname{tr}(M_{iv,i'(v+w)}W_z)\right|^2 .
 \tag{AN17}
$$

This is the square sum of the Bell inner product. By the positivity decomposition $M=RR^\dagger$ and the Hilbert–Schmidt inequality, the square of a single trace is at most the product of the traces of the corresponding two diagonal blocks. Summing over $v$ and applying Cauchy–Schwarz, the maximum value can be attained in $i=i'$, $w=0$, and $W_z=I$. The unnormalized coordinates of the corresponding logical vector are the trace of each diagonal block divided by $\sqrt{155qm}$. All are real numbers. Use this label as the zero point.

<a name="s399-02"></a>

### A logical system

When $g=1/2$, as given by (AN11), has only one common bit, and its logical dimension is 2. For the real principal vector, the logical $X,Z$ two expected squared sums equal $x^2$. Each expectation can be obtained by averaging over the expectations of the corresponding logical Pauli products of all measurement characters, with the modulus not exceeding $1/\sqrt2$. Thus, both moduli are at least $\sqrt{(x^2-1/2)_+}$. For any character, the total change in the expectation due to other labels is at most $t$. Therefore, all expected moduli corresponding to $X,Z$ are not less than those of $\kappa=(\sqrt{(x^2-1/2)_+}-t)_+$. For the squares of the expected moduli $s$, use

$$
s^2\le s/2-\kappa^2(1/2-s).
$$

The sum of squares of the characters after averaging across the two groups is at most $C$, since the sum of squares of all non-unit Pauli operators equals $C$ after removing the factor $g$. This saves (AN15) from the original upper bound.

<a name="s399-03"></a>

### Preliminary exclusion

The normalized sum of squared Pauli expectations of a pure state is one. Outside $H$ each squared expectation is at most $1/2$, so $F\le(1+g)/2$. A high fourth moment requires $g\ge1/4$. Using the bound for nonflipping terms in [Section 398](proof.md#s398) and the bound $1/2$ on the remaining terms gives

$$
F\le1/2+g(J-C/2).
$$

If $x\le1/2$, then $C\le x^2+h(1-x)<0.324$. Under non-zero translation, the large expected generating elements separating the two labels divide the probability into two sides, yielding $(p*p)_s\le2hx$. Hence $J\le C^2+2hx(1-C)$. Thus

$$
J-C/2\le0.293x-(0.176+0.293x)x^2<0.102 .
$$

The last step is to remove the negative terms from $x\le 1/3$, and the rest can be taken as the lower bound enclosed in $0.176+0.293/3$. Therefore, $x>1/2$ is used below.

<a name="s400"></a>

## 400. Excluding a four-dimensional logical system

<a name="s400-01"></a>

### Quarter group

Assume $g=1/4$. If the label $z\ne0$ is flipped, choose a binary linear functional with $z$ = 1 to divide the measurement space into two sides based on its value. The probability on the side outside the zero point is at most $t<1/2$, so the square of the expected value after flipping is at most $4tx$, and also at most $1/2$. Let $r=\min(h,t)$. Using the convolution boundary in [Section 399](proof.md#s399), we can obtain

$$
F\le U(t,C)=\tfrac14[C^2+2rx(1-C)]+\tfrac38 C+
         \min(1/2,4tx)(1-C).
 \tag{AN18}
$$

It is convex with $C$ at $x^2\le C\le x^2+rt$. Appendix AN2 proves it at both endpoints; $U<0.602$ when $0.016\le t\le1/2$, and $U<0.61575$ when $0.006\le t\le0.016$. Hence $t<0.016$.

(AN12) Exclude $B\le2q$ and $m\ge2q$. By the quadratic property and (AN11), only $B=4q,\ m=q,\ j=2,\ u=0$ remains. Let the trace of the four diagonal blocks on the main auxiliary label of (AN17) be divided by $q$. In non-increasing order, we obtain $b_1,b_2,b_3,b_4$. Set $s=b_1+b_2,\ Q=\sum b_i^2=155x>152.52$. There

$$
b_1\le9.02,\qquad \sum b_i\le21.04,\qquad
 Q\le b_1^2+(21.04-b_1)b_2\le21.04s/2 .
$$

The last difference is $(b_1-b_2)(10.52-b_1)$. In particular, it is $s>14.4$.

The translation of common labels can simultaneously exchange the first and second coordinates as well as the last two coordinates. The expectation of this logical Pauli operator in the leading eigenvector is at most $1/\sqrt2$, hence

$$
2(b_1b_2+b_3b_4)\le155/\sqrt2,\qquad b_1b_2<54.81.
$$

Therefore $b_1^2+b_2^2\le9.02^2+(54.81/9.02)^2<118.30$, and $s\le9.02+54.81/9.02<15.1$. These two estimates can be obtained via monotonicity in $b_1\le\sqrt{54.81}$ and the remaining intervals. The logic that separates the first two labels from the last two, denoted by $Z$ characters, has a expected norm of $[2(b_1^2+b_2^2)-Q]/155$ for its main vector. Using $b_3+b_4<6.64$ and the above upper bound, this value lies within $(0.412,0.543)$. More precisely, $s\ge2Q/21.04>14.49$, hence $b_3+b_4<6.55$, the expected modulus of the principal vector is greater than $0.428$.

For the expectation after multiplying by a measurement character, the change in modulus is at most $t<0.016$. Thus, its modulus is in $[0.41,0.56]$. For the square value of this interval $z$, there is $z(1/2-z)>0.055$. Simply checking the two endpoints suffices. Only this set of logical characters saves at least $0.055/4=0.01375$ from (AN18). Hence $t<0.006$, and thus $Q>154.07$, $s>14.6$. But

$$
Q\le9.02^2+(s-9.02)^2+(21.04-s)^2<154.07 ,
$$

Just take the ends on $14.6\le s\le15.1$. The contradiction is eliminated with $g=1/4$.

<a name="s401"></a>

## 401. Excluding a two-dimensional logical system

<a name="s401-01"></a>

### Half group

Let $g=1/2$. In [Section 403](proof.md#s403), row 3 of the table gives $t<0.153$ using (AN14)–(AN15). Thus $x>0.847$. From (AN12), we have $B=4q,m=2q$. The two traces of the maximum label divided by $q$ are denoted as $U\ge V$. There is $U^2+V^2=310x,\ U\le16.02,\ U+V\le21.04$. The square sum is at most $16.02^2+5.02^2$, hence $t>0.09$. Set

$$
u_0=\frac{21.04+\sqrt{620x-21.04^2}}2,\qquad v_0=21.04-u_0 .
$$

Due to the sum constraint under a fixed square sum, $U\ge u_0,\ V\le v_0$. Specifically, $U+V$ decreases on the side of $U\ge V$ as $U$ increases. Now, a unified upper bound $r$ for all non-zero labels is given. It is the minimum among the three numbers: $h$, $t$, and the maximum value of the following four terms.

$$
\frac t2,\qquad
 \frac{v_0^2}{310},\qquad
 \frac{2(16.02-u_0)16.02}{310},\qquad
 0.70711+\frac{v_0^2-u_0^2+2(18.04-u_0)^2}{310}.
 \tag{AN19}
$$

- If the auxiliary labels are different, swapping the left and right sides yields another non-zero result with equal probability. Thus, the first term can be used. If they are the same but neither is the main auxiliary label, the total trace of all these blocks is divided by $q$ at most $21.04-U-V\le v_0$. The second term can be used according to (AN17).

- If all auxiliary labels are primary labels and the common position difference is 1, let the trace of the off-diagonal block between the two diagonal blocks multiplied by the Bell representation be divided by $q$ to be $w$. The matrix $\left(\begin{smallmatrix}U&w\\\bar w&V\end{smallmatrix}\right)$ does not exceed $16.02 I$, because each unit vector yields the trace compressed by the rank $2q$ of the two blocks identified by that Bell representation, divided by $q$, which can be expressed using Ky Fan's transformation. Therefore $|w|^2\le(16.02-U)(16.02-V)$, and thus the third term can be used.

- Finally, assuming the common position difference is zero, the Bell label is not unit. The traces of the two diagonal blocks paired with the Pauli matrix are denoted as $c_1,c_2$ divided by $q$. Both the positive and negative eigenspaces have $q$ dimensions, hence $|c_1|\le18.04-U$. The logical $Z$ contributes $(U^2-V^2)/310$ and $(c_1^2-c_2^2)/310$ at the zero point and this label, respectively. In the measured characters, only those with the specified symbol in the second term are taken for averaging, and everything except the zero point and that point is eliminated. Thus $U^2-V^2+|c_1^2-c_2^2|\le310/\sqrt2$. This yields the fourth upper bound of $(c_1^2+c_2^2)/310$.

[Section 403](proof.md#s403), line 4: using (AN19) as the upper bound on the right-hand side, leads to a strict contradiction. At this point, only $g=1$ remains.

<a name="s402"></a>

## 402. A full measurement group and two parallel codes

<a name="s402-01"></a>

### Three of the largest probabilities

When $g=1$, $j=u=0,\ m=B$. Line 0 of [Section 403](proof.md#s403) excludes $t\ge0.25$, hence $x>0.75$. When $B\ge4q$, it contradicts (AN12). To exclude the smaller $B$, the conditions of the concentration theorem are applied.

$$
q^{-1}\sum_{i<q}\lambda_i^2\le115.
 \tag{AN20}
$$

If $B\le q$, the rank of the matrix of the maximum label vector is at most $q$, then $155x\le115$ is a contradiction. Therefore $B=2q$.

For theorem 42.2, (AN20), it is directly derived from $a^2\le9.02^2$. For theorem 42.1, the square sum of the last four numbers is at least $310-2\cdot131=48$, hence $\lambda_1\ge\lambda_3\ge\sqrt{12}$, and $\lambda_0+\lambda_1\le18.04$. Thus $\lambda_0^2+\lambda_1^2\le(18.04-\sqrt{12})^2+12<230$. Neither of the two main theorems requires additional assumptions.

Let the main auxiliary block be block zero. Its trace divided by $q$ equals $v=\sqrt{310x}\le16.02$, hence $t>0.172$. Let

$$
r=\min\{h,t,(21.04-v)^2/310\}.
 \tag{AN21}
$$

The trace of non-unit Bell labels on the main block divided by $q$ is at most $18.04-v$. The total trace of the other diagonal blocks divided by $q$ is at most $21.04-v$. These are connected by the Gram bound. When there is exactly one auxiliary tag equal to zero, using the same two-block variational method in [Section 401](proof.md#s401), the trace norm squared after division by $q$ is at most $(16.02-v)16.02$, and less than $(21.04-v)^2$, due to $v>\sqrt{232.5}$. This proves (AN21).

[Section 403](proof.md#s403), lines 1 and 2 give $t<0.18,\ S>0.0106$. Then $v>15.94$, and $r<0.084$. Take the two non-zero points with the highest probability, denoted as $y,z$ in order. From

$$
0.0106<S\le y^2+z(t-y)\le ty
$$

The estimates give $0.058<y<0.084$ and $z>(0.0106-y^2)/(0.18-y)$. Appendix AN2 verifies the three bounds derived from this.

$$
z>0.036,\qquad y+z>0.117,\qquad yz>0.003 .
 \tag{AN22}
$$

Therefore, both of these are within the same non-primary auxiliary diagonal block. In fact, the non-unit Bell label of the primary block is at most $(18.04-15.94)^2/310$, the distance between the primary block and other blocks is at most $(16.02-15.94)16.02/310$, the distance between two different non-primary blocks is at most $5.10^2/1240$, and all are less than $0.036$. If both non-primary diagonal blocks reach $0.036$, then the sum of the trace divided by $q$ is at least $2\sqrt{310\cdot0.036}>5.10$, which is impossible. The positive option $y$ corresponds to the Bell label unit.

The main block and the auxiliary label of this non-main block form an affine line. Thus, the sum of the two blocks is the stabilizer code $P$ of rank $4q$. The $0,y,z$ positions in measurement all lie within $P\otimes\bar P$. Their total mass exceeds $0.82+0.117=0.937$, which gives (AN9).

<a name="s403"></a>

## 403. Rational intervals for the concentration argument

<a name="s403-01"></a>

### Five intervals

The following table presents all inputs and outputs from Appendix AN1. They are all denoted as (AN14). When $g=1/2$ is applied, (AN15) is subtracted. The general upper limit is $r=\min(h,t)$, and this general upper limit is also retained for specific cases. Line 2 additionally requires $S\le0.0106$, while $S$ in the remaining lines is initialized by $S\le ht$. The residual in the table is the minimum value of $0.602$ minus the upper bound of each end interval, multiplied by $10^{10}$.

| Row | $g$ | $t$ Closed interval | Upper limit of the tail | Number of terminal intervals | Maximum depth | Residual amount |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | $[0.25,0.5]$ | General | 417 | 19 | 216067 |
| 1 | 1 | $[0.18,0.25]$ | (AN21) | 330 | 17 | 84309 |
| 2 | 1 | $[0.172,0.18]$ | (AN21) | 12 | 11 | 2826900 |
| 3 | $1/2$ | $[0.153,0.5]$ | General | 228 | 20 | 204091 |
| 4 | $1/2$ | $[0.09,0.153]$ | (AN19) | 146 | 18 | 210544 |

<a name="s403-02"></a>

### Rounding direction

For $t\in[l,b], S\in[s,S_+]$ use $1-l$ as an upper bound on $x$. Enlarge $r$ using $t=b$. In (AN19) and (AN21) round the radical in $u_0,v$ downward, increasing $v_0$ in (AN19) accordingly. If $u_0>16.02$ is itself infeasible, this step has no effect on the cover. The total mass at the tail is at most $b$, and each component is at most $r$. Therefore

$$
S\le \lfloor b/r\rfloor r^2+(b-\lfloor b/r\rfloor r)^2 .
 \tag{AN23}
$$

This is obtained by filling the probability with as many $r$ terms as possible, followed by an extra remainder, without reducing the total or the upper limit. The program first uses this formula to reduce $S_+$.

In (AN13) bound each positive contribution at its upper endpoint. For a negative contribution take the lower endpoint of its absolute value and restore the minus sign. For example, $E_3\le b^3-3ls+2rS_+$. In the last term of $E_4$ choose the coefficient according to $u\in[0,r]$ to maximize $8bu-6u^2$. If the upper bound is negative the rectangle is infeasible. Round the square root in (AN15) downward and $C$ upward. Use $10^{10}$ as a common denominator. Retain the denominator factors in products until the last step and use integer square roots with directed rounding. The program variable for $g$ represents twice the actual $g$. Bisect each rectangle until its upper bound is strictly below the target. The check covers the intervals by inequalities throughout.

[Section 400](proof.md#s400)’s $U(t,C)$ is split at $0.14645$. The left side uses $r=t$ and $4tx$, while the right side uses $r=0.14645$ and $1/2$. After selecting the $C$ endpoint, the number of terms in the expressions is at most 4. Appendix AN2 converts to a Bernstein basis via forward difference interpolation, and all 30 coefficients of the six quartic polynomials are positive. For (AN22), the same procedure multiplied by a positive denominator $0.18-y$ was used to test three cubic polynomials. Combining with previous sections, these finite tests complete the proof of Theorem 42.3. $\square$

<a name="s404"></a>

## 404. The fourth label and a sharp bound for four blocks

<a name="s404-01"></a>

### Lemma 42.5 (Contribution outside the subspace)

In the measurement coordinates of [Section 398](proof.md#s398), any affine subspace is chosen as the retention label. The external probability is $\delta\le0.063$. Let $\psi_{\rm in}$ be the unnormalized vector that retains only the internal labels, then

$$
F(\psi)\le F(\psi_{\rm in})+14.2\delta^2 .
 \tag{AN24}
$$

Here, no strong expectation conditions are required. Any computational labels in Clifford coordinates can be used. During the proof, the term where all eight points are interior is retained as originally in the derivation of (AN16). Other mappings whose images are interior can only be empty, a single point, two points, or four points in the plane. For a given position pattern, Cauchy–Schwarz is applied using two complementary affine bases. If there are $n$ internal points, then the upper bound is $(1-\delta)^{n/2}\delta^{(8-n)/2}$. Since the four positions in each group determine the affine mapping uniquely, and the two groups are summed independently, the position constraints of the other group can be ignored. Counting separately, the total error is at most

$$
\delta^4+8\sqrt{1-\delta}\,\delta^{7/2}
 +28(1-\delta)\delta^3+14(1-\delta)^2\delta^2
 \le14.2\delta^2 .
$$

<a name="s404-02"></a>

### Four measurement labels

Back to Theorem 42.2. Let $0,Y,Z$ be the three labels selected from [Section 402](proof.md#s402), with a probability of $x,y,z$. Keep the plane formed by them. The fourth label is $Y+Z$, with an actual probability of $w_0$, and mass outside the plane is $\eta\le1-x-y-z<0.063$. Let it be

$$
J_4(u)=\sum_i u_i^4+14\sum_{i<j}u_i^2u_j^2+168\prod_i u_i,\qquad
 w=1-x-y-z .
 \tag{AN25}
$$

$g=1$ The temporal logic system is one-dimensional. By using (AN16) and in-plane mapping counting, the internal contribution is at most $J_4(x,y,z,w_0)$. Replacing $w_0$ with $w$ results in an increment of at least

$168xyz\,\eta+14x^2\eta^2$. By (AN22),

$168\cdot0.82\cdot0.003>(14.2-14\cdot0.82^2)0.063$.

Therefore

$$
F(N)\le J_4(x,y,z,w),
 \tag{AN26}
$$

And $\eta>0$ is strict.

<a name="s404-03"></a>

### Spectrum difference and ordering

Let $\ell=A-v$, here $A=a+b$, $v=\sqrt{310x}$. There is $0\le\ell<0.08$. Define

$$
X_\ell=\frac{(A-\ell)^2}{310},\quad
 Y_\ell=\frac{(c+d+\ell)^2}{310},\quad
 Z_\ell=\frac{(c-d+\ell)^2}{310},\quad
 W_\ell=\frac{(a-b)^2+(2A-4c)\ell-3\ell^2}{310}.
 \tag{AN27}
$$

The sum of four numbers is 1, $X_\ell=x$. From $a^2+b^2\le9.02^2+7^2$ and $c+d\le5.10$, we obtain $c>4.82$, because $c(c+d)\ge c^2+d^2$. There is also $0\le a-b<2.10$. Thus, within $[0,\ell]$, $W$ is non-negative and less than $0.023$, $Y,Z$ is all less than $0.084$, and $Y\ge Z>W$.

(AN17) gives $\sqrt{310y}\le c+d+\ell$. For the second diagonal block, $y$ is a unit Bell label, and $z$ comes from a trace-free Pauli matrix. The sum of the absolute values of the two traces equals twice the larger trace in the corresponding positive and negative half-spaces. The rank of this half-space is $q$, and the rank is added with the main block to give $3q$. By Ky Fan's bound,

$$
\sqrt{310y}+\sqrt{310z}\le2(c+\ell).
$$

If $y,z,w$ is rearranged in a non-increasing order, the maximum value still does not exceed $Y_\ell$, due to $w<0.063<Y_\ell$. The two largest values also satisfy the same square root upper bound. If one of them is $w$, the relevant upper bound is

$\sqrt{310\cdot0.084}+\sqrt{310\cdot0.063}<2\cdot4.82$

That’s it. The square sum of two non-negative numbers has an upper bound both for the maximum term and for the total sum. In most cases, the value obtained by using the maximum term first. Therefore, after reordering, the sum of the first two terms does not exceed $Y_\ell+Z_\ell$. That is, $(Y_\ell,Z_\ell,W_\ell)$ dominates $(y,z,w)$.

For any two coordinates $s_1,s_2$ in (AN25), and the other two coordinates are denoted as $s_3,s_4$.

$$
\partial_1 J_4-\partial_2 J_4=
 4(s_1-s_2)\big[s_1^2+s_2^2-6s_1s_2+7(s_3^2+s_4^2)-42s_3s_4\big].
 \tag{AN28}
$$

When $s_1,s_2$ are tail coordinates, $s_3=x>0.82,\ s_4<0.084$. The brackets are strictly positive, and $7x(x-6s_4)-6(0.084)^2$ can serve as a lower bound. Therefore, among the three tail coordinates, each true average of the larger term towards the smaller term strictly reduces the function. From the primary order comparison, (AN26) does not exceed $J_4(X_\ell,Y_\ell,Z_\ell,W_\ell)$. Equality requires the three tail numbers to be identical, with at most a permutation difference.

In (AN27), when comparing $X$ with any trailing coordinate, the brackets in (AN28) are also positive. Keeping the square terms of the other two coordinates, denoted as $7(s_3^2+s_4^2)-42s_3s_4\ge-28s_3s_4$, yields a strictly positive lower bound $0.82(0.82-6\cdot0.084)-28(0.084)^2$. As $\ell$ increases, $X$ decreases, the other three terms remain non-decreasing, and $W$ strictly increases. Therefore, the maximum value is at $\ell=0$, and the directly expanded $J_4(X_0,Y_0,Z_0,W_0)$ equals (AN7). This identity can also be viewed as applying a normalized two-point Hadamard transformation to two pairs of amplitudes respectively.

<a name="s404-04"></a>

### Equality

Equality requires $\ell=0$ and $y=Y_0$, since the fourth combined probability is strictly less than $Y_0$. Thus, the two diagonal blocks achieve the full trace $q(a+b+c+d)$, and by positivity, $M=PMP$. Both sides are supported on such a rank $4q$ code at (AN8) equality. By using local Clifford and simultaneously removing the respective fixed auxiliary states, the remaining regions on both sides have $4q$ dimensions. Refer to the first part of Theorem 38.1 in [Section 356](proof.md#s356) and the equality characterization in [Section 364](proof.md#s364). The reverse process follows from the invariance of Pauli permutations. Theorem 42.2 is proven. $\square$

<a name="s405"></a>

## 405. Compression loss and equality at rank eight

<a name="s405-01"></a>

### Compression

Proof of Theorem 42.1. For any $N$ pairing matrix in (AN8), if $F(N)<0.602$ then $F(N)<F_*$. Otherwise, take the projection $P$ from Theorem 42.3, which has rank eight. The compression $X=PNP$ is represented in two code coordinates, and the out-of-code probability is $\delta$. Removing fixed ancillary qubits by local Cliffords leaves $F(X)$ unchanged, since a pure stabilizer factor has normalized fourth Pauli moment 1. Denote the eigenvalues of $X$ inside the code in decreasing order by $\mu'_i$, $p'_i=(\mu'_i)^2$. The min–max principle for compressions gives $0\le\mu'_i\le\mu_i$, hence $\sum_i(p_i-p'_i)=\delta$.

At this point, there are only three qubits on each side. Using the full-dimensional comparison in [Section 222](proof.md#s222) (X10), or directly from Kang’s three-qubit theorem [R237](references.md#r237),

$$
F(X)\le D(p')+1344\sqrt{\prod_i p'_i}.
$$

First, normalize the positive eigenvalues, and then use this comparison. The homogeneity and continuity allow for zero eigenvalues. The external results are applicable only in this compressed dimension. The compression error for any large register requires further proof.

<a name="s405-02"></a>

### First-order loss

Take point $s$ on the segment between $p'$ and $p$. The Hessian diagonal elements of $D$ are $12s_i^2+28\sum_{j\ne i}s_j^2$. The off-diagonal elements are

$$
56s_i s_j+168\sum_{\{k,l\}}s_k s_l ,
$$

Here, $\{k,l\}$ and $\{i,j\}$ are disjoint, and $k\oplus l=i\oplus j$. The other six points are exactly divided into three pairs. Thus, using $2s_k s_l\le s_k^2+s_l^2$, all matrix elements lie within $[0,84V]$. The integral remainder of the Taylor formula and (AN4) give

$$
D(p)-D(p')\ge\delta\min_i\partial_i D(p)-42V\delta^2
 \ge0.9\delta ,
 \tag{AN29}
$$

Because $42\cdot0.063=2.646$. The determinant terms are monotonic with respect to each coordinate. Taking the auxiliary points on both sides as calculation labels, and retaining the direct product of the two codes, which is an affine subspace. Combined with (AN24), we obtain

$$
F_*-F(N)\ge (0.9-14.2\delta)\delta\ge0.0054\delta .
 \tag{AN30}
$$

<a name="s405-03"></a>

### Equality cases

Substituting the upper bound back into (AN8) yields (AN5), and the ordered state reaches it. When equality holds, both paired matrices take equal values. (AN30) forces both sides of leakage to be zero, so the Schmidt supports on both sides are eight-dimensional stabilizers codes. The second side takes the complex conjugate according to the coefficient matrix convention. [Section 216](proof.md#s216). The conditions for the support of Theorem 26.2 are satisfied. By this theorem and the equalities in [Sections 222](proof.md#s222)–225, the original state must be in $\mathcal O_\mu$. The reverse is obtained via the local Clifford permutation of Pauli. $\square$

<a name="s406"></a>

## 406. Stability, a parameter box and cross-checks

<a name="s406-01"></a>

### Corollary 42.6 (A register-independent constant)

Under the assumptions of Theorem 42.1, let $F_*>0.602$. Also define $\beta=\min_i\mu_i$, $\Delta=F_*-F(Z)$, and $d_0=\min(10^{-4},(F_*-0.602)/2)$. Then

$$
\operatorname{dist}_2(\psi_Z,\mathcal O_\mu)
 \le\max\{3\cdot10^{10}\beta^{-17/4},2d_0^{-1/4}\}\Delta^{1/4}.
 \tag{AN31}
$$

When $\Delta>d_0$, the distance should be at most 2. Otherwise, (AN8) indicates that each pairing value is at least $F_*-2\Delta\ge0.602$. Let its code projection and leakage be $P_U,P_V$ and $\delta_U,\delta_V$, respectively, and denote $Z'=P_U ZP_V,\ \theta=1-\|Z'\|_{\rm F}^2$. Since $\|PNP\|_{\rm F}^2\le\operatorname{tr}(PN^2)$ and the two local projections are commutative, we have

$$
\theta\le\delta_U+\delta_V\le 2\Delta/0.0054\le400\Delta\le0.04 .
$$

Perform the singular value decomposition of $Z'$ within two dimensions, and replace the non-increasing order of singular values $\nu_i$ with $\mu_i$ to obtain $\widetilde Z$. Since $\nu_i\le\mu_i$ and $\sum_i(\mu_i^2-\nu_i^2)=\theta$,

$\|\widetilde Z-Z'\|_{\rm F}\le\sum_i(\mu_i-\nu_i)\le\theta/\beta$.

Within the unit ball, the Lipschitz constant of $F$ is at most 8. Indeed, any change in the Pauli expectation is at most twice the vector distance, and the expectation $a,b$ satisfies $|a^4-b^4|\le2|a-b|(a^2+b^2)$. The squared norm of the normalized vector of Pauli expectations is at most one. Use (AN24) for $Z$ and $Z'$, and then compare $Z'$ with $\widetilde Z$ to obtain

$$
F_*-F(\widetilde Z)\le \Delta+14.2\theta^2+8\theta/\beta
 \le10^4\Delta/\beta .
 \tag{AN32}
$$

Finally, applying (X3) from [Section 216](proof.md#s216) and Theorem 26.2 to $\widetilde Z$, along with $\sqrt\theta+\theta/\beta$, yields (AN31). The constants are not optimized here. $\square$

<a name="s406-02"></a>

### The entire box is tested

Let $r$ be the integer vector of (AN6), $l_i=100r_i-1,\ u_i=100r_i+1$, and $m=\sum l_i^2,\ n=\sum u_i^2$. The coordinate intervals are disjoint and maintain a non-increasing order. For the three prefix sums of (AN2), the upper bound on the numerator is given by $u_i$, and the normalization factor is $\sqrt{310/m}$. $L$ is denoted by $155\sum_{i<4}u_i^2/m$. Appendix AN4 uses integer comparisons to verify all strict upper bounds. Writing $l^2$ for coordinatewise squaring, we also have

$$
F_*\ge\frac{D(l^2)+1344\prod_i l_i}{n^4}>0.60214,\qquad
 \min_i\partial_iD(p)-2.646V
 \ge\frac{\min_i\partial_iD(l^2)}{n^3}
       -\frac{1323\sum_i u_i^4}{500m^2}>1.1374 .
$$

The polynomial coefficients are assumed to be non-negative here. The optimal value at the center is exactly

$$
F_*=\frac{6189904921634617669241209}{10277626630116539788401609}.
$$

<a name="s406-03"></a>

### Two sets of complex calculations

Appendix AN1 verifies the five rows of [Section 403](proof.md#s403) using 1,133 end rectangles. AN2 verifies six quartic functions and three cubic functions. AN3 counts the affine images and checks the four groups of spectra. AN4 verifies the center and the entire parameter box. Another implementation uses rational number operations and three-point division, yielding 463, 377, 9, 247, and 121 end rectangles in total, for 1,217 rectangles. The additional checks use 20 intervals for (AN18) and 2,600 intervals for (AN22). They verify the four-block value by a Walsh transform and enumerate 2,752 nonbijective affine maps to check the rank-eight polynomial and its derivatives. The two implementations test finite inequalities and arithmetic identities. The analytic reduction uses the cited results under the hypotheses given above.

<a name="s407"></a>

## 407. Sources and remaining cases in rank eight

<a name="s407-01"></a>

### Scope of the results

[Open Quantum Problems E27](references.md#r230) distinguishes arbitrary embeddings from small registers. At order two the rank-eight theorem is credited to Saturnboots. General rank nine remains open. The first criterion in [Section 396](proof.md#s396) allows eight distinct amplitudes, any complex unitary unitary transformation, and any finite ancillary qubits. The second criterion covers the examples left by [Section 395](proof.md#s395). Both provide sufficient conditions. For example, $(8,7,6,5,4,3,2,1)$ has $T=18\sqrt{310/204}>21.04$ in $q=2$, which does not satisfy (AN2). This calculation produces no counterexample. The companion proves the order-two value through rank eight and treats a restricted range at rank nine.

<a name="s407-02"></a>

### Directly proceed with work

Sierant’s preprint [R242](references.md#r242) presents the low-rank theory. Xiao’s rank-7 manuscript [R224](references.md#r224) and Left to Solve’s rank-7 problem [R205](references.md#r205) record the mathematical proofs and Lean acceptance tasks of the platform, respectively. The latter remains open, so it cannot be used to conclude that the former is incorrect. Kang’s repository [R237](references.md#r237) indicates version 0.4, which details the contributions of ChatGPT and Codex. The theorems, proofs, and certificates are identical to those in 0.2. Its conclusions require at most three qubits per side, and it cannot replace (AN29)–(AN30) directly. Donahue’s project [R266](references.md#r266), along with the E27 catalog, also reveals the work involved by Gemini.

<a name="s407-03"></a>

### Scope of the rank comparison

At order two the [rank-eight theorem](Rank-Eight-Proof.md) applies on arbitrary registers. The broader question for larger ranks remains open beyond the stated spectral and support conditions.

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

<a name="s345"></a>

## 345. Removing the amplitude-gap restriction at separated drops

<a name="s345-01"></a>

### Abstract

For a bipartite pure state of given Schmidt spectrum can larger registers yield smaller order-two stabilizer Rényi entropy than the decreasing computational-basis arrangement? For a family with arbitrarily many drops we prove optimality and determine all optimizers. For a four-block drop we remove the upper bound $1/1500$ on the ratio of amplitude differences in [Section 342](proof.md#s342). The key is to compare together the terms with zero, one and two smaller truncations. The quadratic term arising from the two small truncations is sufficient to control the linear term. Therefore, only three moments need to be estimated simultaneously, without the need to prove the bounds for all single-point operators separately.

The dimension of the storage registers on both sides $d_A,d_B$ is a power of two. Defined for the pure state $\psi$

$$
F_2(\psi)=\frac1{d_A d_B}\sum_{W_A,W_B}
 |\langle\psi,(W_A\otimes W_B)\psi\rangle|^4,\qquad
 M_2(\psi)=-\log_2 F_2(\psi).
$$

For each side, take the entire Hermitian Pauli tensor product of $I,X,Y,Z$. Assume that the square sum of the non-increasing order non-negative Schmidt amplitudes $\mu_0\ge\cdots\ge\mu_{R-1}>0$ is 1, and then zero out the remaining terms. Denote as

$$
\Delta_j=\mu_{j-1}-\mu_j,\qquad
 \mathcal S=\{j\ge1:\Delta_j>0\},\qquad
 \phi_\mu=\sum_{i<R}\mu_i |i,i\rangle .
$$

$\mathcal S$ includes the last drop $R$. The computational basis labels are numbered as binary integers, with a varying number of zeros added at the high positions on both sides. The Clifford unitary transformation preserves the unitary property of the Pauli group.

<a name="s345-02"></a>

### Theorem 37.1

For every drop at an index $r\in\mathcal S$ other than a power of two, denote by $D$ the smallest power of two strictly greater than that index. We require only

$$
q=D-r\text{  is a power of two },\qquad
 j\in\mathcal S,\ j<r\ \Longrightarrow\ j\le q .
 \tag{AI1}
$$

Then for any $d_A,d_B\ge R$, under all complex unitary transformations of the spectrum,

$$
\max F_2=F_2(\phi_\mu)=\sum_{f:\mathbb F_2^3\to\mathbb F_2^n\ {\rm affine}}
             \prod_{v\in\mathbb F_2^3}\mu_{f(v)},\qquad
 \min M_2=-\log_2 F_2(\phi_\mu).
 \tag{AI2}
$$

Take any $2^n\ge R$. The affine mapping allows for degradation. The optimal state is precisely $\phi_\mu$, obtained through the Clifford unitary and overall phase on both sides.

Due to $D/2<r<D$, (AI1) automatically yields $D/q\ge4$. Here, $D/q=4$ is referred to as the four-block case, that is, $r=3q$. Now, the spectral drop can be taken as

$$
1,\ 3,\ 12,\ 48,\ 192,\ \ldots
$$

For any finite prefix, the amplitude difference between adjacent layers can be chosen as any positive number, and finally normalized uniformly. More generally, for any power of two $q$, any positive number $a>b$ yields a relative amplitude $(a,b^{[3q-1]})$ that satisfies the theorem. Here, $b^{[k]}$ denotes $k$-fold repetition. In the example in [Section 342](proof.md#s342), $a=2,b=1$ is no longer required by $q\ge512$.

| Relative amplitudes | Normalization divisor | Spectral drops | Maximum $F_2$ |
| --- | --- | --- | --- |
| $8,5,3^{[4]},1^{[2]}$ | $\sqrt{127}$ | $1,2,6,8$ | $129283813/260144641$ |
| $7,5^{[2]},2^{[9]},1^{[4]}$ | $\sqrt{139}$ | $1,3,12,16$ | $152906053/373301041$ |
| $19,7^{[2]},4^{[9]},1^{[36]}$ | $\sqrt{639}$ | $1,3,12,48$ | $4996992253/18525115449$ |

This theorem retains the restriction on the location of the spectral drops. For example, $2,3,8$ does not satisfy (AI1), because $q=1$ corresponds to $3$. This paper does not address all rank eight spectra.

<a name="s312"></a>

## 312. A termwise comparison for cubes and truncations

<a name="s312-00"></a>

Write $\Omega=\mathbb F_2^3$, for $d=2^n$ let

$$
|\mathcal A_d\rangle=\sum_{f:\Omega\to\mathbb F_2^n\ \mathrm{affine}}
           \bigotimes_{v\in\Omega}|f(v)\rangle,\qquad
 \mathcal B_d(L)=\langle\mathcal A_d|\bigotimes_v L_v|\mathcal A_d\rangle .
$$

No normalization is performed here. It is divided into upper and lower sides along a coordinate, and paired along that coordinate. The labels on the two sides are $x_1,\ldots,x_4$ and $x_1+b,\ldots,x_4+b$, followed by $\sum x_j=0$. This is precisely the result of vectorizing $d^{-1}\sum_{\gamma} W_\gamma^{\otimes4}$ using rows and columns, and $W_\gamma$ traverses $\mathcal P_d$. In fact, the phase of $W_{b,c}=i^{\sum_j b_jc_j}X^bZ^c$ to the fourth power is 1, and the condition for the XOR sum to be zero is given. Any affine coordinate transformation preserves this vector.

The four affine-independent vertices form the information set. That is, the values of these four points uniquely determine an affine mapping. Its complement is also an information set, because four distinct points are related only when their XOR is zero, and the total XOR of eight vertices is zero. Therefore, the unnormalized reduction matrix on any information set is the identity matrix. For the semidefinite contraction, $\mathcal B_d$ is non-negative and monotone in each argument, which magnifies the factors outside the information set to the identity matrix, yielding an upper bound for the product of the traces of the four vertices on that set. For arbitrary matrices the following bound also holds

$$
|\mathcal B_d(L)|\le\prod_{v\in\Omega}\|L_v\|_{\rm HS}. \tag{AF3}
$$

Sum separately over the information set and its complement. Their two sets of labels are in bijection. Apply Cauchy–Schwarz to the product of the two families of matrix elements.

Write the dual shape as a coefficient matrix $Z=U\operatorname{diag}(\mu)V^\dagger$. Let $U_j,V_j$ represent the first $j$ columns, and set $T_j=U_jV_j^\dagger$, $P_j=U_jU_j^\dagger,\ P'_j=V_jV_j^\dagger$. Thus $Z=\sum_{j\in\mathcal S}(\mu_{j-1}-\mu_j)T_j$. Expand $F_2$ using the above vectorization identity. Each vertex independently selects an $j_v\in\mathcal S$, whose coefficients are the product of eight positive differences. The corresponding matrix elements are

$$
\langle\mathcal A_{d_A}|\bigotimes_v T_{j_v}^{[v]}|\mathcal A_{d_B}\rangle ,
 \qquad T^{[v]}=\begin{cases}\bar T&v\text{  above },\\ T&v\text{  below }.\end{cases}
$$

The horizontal lines indicate individual conjugations. Using partially equidistant initial and final projections as well as Cauchy–Schwarz, the absolute value is at most the geometric mean of $\mathcal B_{d_A}(P_{j_v}^{[v]})$ and $\mathcal B_{d_B}((P'_{j_v})^{[v]})$. In the case of a non-increasing order of computational bases, the matrix element equals the number of affine mappings satisfying $f(v)<j_v$, denoted as $N(\mathbf j)$. It suffices to prove that both sides of the projection expressions do not exceed this value item by item. Expanding the ordering state yields the counting formula for (AF2) simultaneously. When falling on the $R$ th label, the increased high bit remains zero, so the count is independent of the $n$ selection.

The following operates on one side. The dimension is denoted as $d$, abbreviated as $\mathcal B=\mathcal B_d$. Let $P=P_r$ be the projection of rank $r$. $k$ represents the number of $r$ elements among the eight positions.

- If these points are affine independent, including the empty set, the information set is selected greedily in ascending order of rank. Each skipped position is an affine combination of the selected positions, and its threshold is a power of two. Labels less than this threshold form a subspace, so every valid assignment on the information set is validly extended. The trace product upper bound equals $N(\mathbf j)$.

- If $k=4$ and they are coplanar, or $k=5$, then this set of points contains a unique four-point plane. At five points, the remaining three points determine a plane. The parallel complement plane can be taken as such. Keep this four-point plane and the smallest threshold point outside it. Denote the rank of the latter as $e$, and the other three items are scaled to identity matrix. At five points, $e=r$. In the ordered state, this amplification is lossless, as the labels on the surface are all less than $D$, and the threshold for the remaining three points is a power of two not less than $\max(D,e)$.

- If $k\ge6$, then this set of points forms a full cube, and the remaining positions are enlarged to unit matrices. The values of all points in the ordered state are limited to the first $D$ values, so the enlargement is still harmless.

The optimal upper bounds for the plane, six-point, seven-point, and eight-point cases will be presented respectively. The key point is that a single projection is used across all positions of the same rank, allowing conjugation depending on the surface.

<a name="s313"></a>

## 313. Projection inequalities on four, six, seven and eight points

<a name="s313-00"></a>

Let $s=r/D$, $w=q/r=1/(L-1)$, then $s=1/(1+w)$. The Pauli label group is $\Gamma=\mathbb F_2^{2n}$, and the symplectic pairing symbol $\chi_\gamma(i)$ is defined by $W_\gamma W_i W_\gamma=\chi_\gamma(i)W_i$. Let $\widehat b_\gamma=\sum_i\chi_\gamma(i)b_i$, and combine

$$
c_i=\operatorname{tr}(PW_i)/r,\qquad
 a_i=c_i^2,\qquad \pi_i=(r/d)a_i,\qquad
 u_i=\operatorname{tr}(PW_iPW_i)/r .
$$

Pauli orthogonal expansion gives $\sum\pi_i=1,\ u=\widehat\pi,\ 0\le u_i\le1,\ \sum u_i=dr$. Define

$$
E=\frac rd\sum_i a_i^2=\frac1{dr}\sum_i u_i^2,\qquad
 V=\frac1{dr}\sum_i u_i^3
   =\left(\frac rd\right)^2\sum_{i,j}a_i a_j a_{i+j}. \tag{AF4}
$$

Also, let $Y$ be equivalent to $\mathcal B(P^{[v]})/r^4$, and $W$ be the same normalized value after one of the factors is replaced by an identity matrix. Translating a vertex or swapping the two sides and taking the complex conjugate does not change the latter. Thus, the position of the defect is arbitrary.

<a name="s313-01"></a>

### Theorem 34.2

For any rank $r=D-q$ projection $P$, and dimension $d\ge D$ is arbitrary, then $E,V,W,Y$ does not exceed the following corresponding constants.

$$
\begin{aligned}
 E_*&=(1+w^3)/(1+w),& V_*&=w+(1-w)^3,\\
 W_*&=\frac{w+w^4+(1-w)^3+4(1-w)w^3}{1+w},&
 Y_*&=\frac{w+(1-w)^4+w^4+8(1-w)w^3}{1+w}.
\end{aligned} \tag{AF5}
$$

Any equality is equivalent to $P=P_D-P_q$. Here, $P_q\le P_D$ is the stabilizer code projection of rank $q,D$, that is, the projection of the common eigenspace of the commuting Pauli matrices. For any two distinct positions, the value of the six-point operator equal to the identity matrix divided by $r^4$ is at most $V_*$, and the sorted projection also achieves these upper bounds.

<a name="s313-02"></a>

### Plane and two defects

[Section 312](proof.md#s312): The magnification of the plane branches is precisely $e r^3 E$. In the row and column affine mappings of the sum, the three off-plane unit matrices force the two mappings to be identical across the entire parallel plane. The fourth label can be freely summed, yielding the trace $e$. The four row labels on the plane are XORed to zero, and the column labels result from a common translation. Thus, the value on the plane is $d^{-1}\sum_i\prod_{v\text{  on the face }}\operatorname{tr}(P^{[v]}W_i)$. Write $W_i^{\mathsf T}=\epsilon_i W_i$, where $\epsilon_i=\pm1$. Each plane contains an even number of conjugate positions, and the signs cancel out, resulting in $r^3 E$.

Generally, any pairing direction is chosen, and $A_j,B_j$ represents the matrices actually placed at four pairs of positions on the relative surfaces. The vectorized formula is given as follows

$$
\mathcal B=d^{-2}\sum_{i,k}\prod_{j=1}^4
       \operatorname{tr}(W_i A_j W_k B_j^{\mathsf T}). \tag{AF6}
$$

Along the pairs of the difference between the two defects, the empty pairs give $d\,\delta_{ik}$. If the two defects were originally on opposite sides, each remaining pair also crosses the original plane, and each trace is $r u_i$. Therefore, the value of six points is $r^4 V$. If the two defects were originally on the same side, each remaining trace is $\operatorname{tr}(PW_i\bar P W_i)=r\,\widehat{\epsilon\pi}_i$. Expanding the third power and summing over $i$ yields a triplet with an XOR of zero, where each term is the product of three $\epsilon$, and the absolute value is at most $r^4 V$. The two real diagonal projections have the same six-point values.

<a name="s313-03"></a>

### Seven-point interpolation

Let $T_{ik}=\operatorname{tr}(PW_iPW_k)/r$, $U_{ik}=\operatorname{tr}(PW_iW_k)/r$. $T$ is real and symmetric, $U_{ki}=\overline{U_{ik}}$. In (AF6), using the original partition, swapping indices or taking conjugates does not affect the real sum, hence

$$
Y=d^{-2}\sum_{i,k}T_{ik}^4,\quad W=d^{-2}\sum_{i,k}T_{ik}^3 U_{ik},\quad
 d^{-2}\sum_{i,k}T_{ik}^2|U_{ik}|^2=V,\quad W^2\le Y V .\tag{AF7}
$$

The third formula involves splitting the original two sides, removing points from two different pairing slots, and then re-pairing according to the difference between the defects. The last formula is Cauchy–Schwarz. $Y=F_2(|P\rangle/\sqrt r)$. By theorem 33.1 and taking $b=1,\alpha=2$, we obtain $Y\le Y_*$. When equality holds, the reduction matrix is taken for the first side, yielding the form described in $P$. Conversely, using a Clifford on one side to simultaneously normalize both codes, and its conjugate on the other side, suffices. This standardization is also discussed in [Section 321](proof.md#s321).

<a name="s313-04"></a>

### Choice of constants

Take the ordering projection, which is a $D$-dimensional coordinate subspace minus a $q$-dimensional affine block. It can be computed in $D$ dimensions first, since the excess high-order terms are zero in the affine space formed by all the retained points. The non-zero character coefficients of $E$ have an absolute value of 1 and $L-1$ $w$. $u_i$ The relative intersection quantity of the two sets after translation is, according to $L$ quotient groups, equal to 1 and $L-1$ $1-w$ respectively, yielding the first two equations of (AF5). $Y_*$ is directly substituted from (AE1). $W_*$ can be handled via the seven-point inclusion-exclusion method, as described in [Section 319](proof.md#s319). All four quantities remain unchanged under the Clifford conjugate of $P$, the Pauli labels of the first three moments are permuted, and the matrix signs of $T,U$ in (AF7) cancel each other out.

Let $K=W_*^2/Y_*$. There is $K\le V_*\le E_*$ between the sorted state and $0\le u_i\le1$. When $w=1/3$,

$$
(E_*,V_*,W_*,Y_*,K)=(7/9,17/27,5/9,5/9,5/9).
$$

When $0\le w\le1/7$, $K>3/4$. When $0\le w\le1/15$, $K>4/5$. The polynomial obtained by cross multiplication is provided in Appendix AF1. Below, $V<K$ is proved when the code is far from the candidate value, and the seven-point equality is excluded by (AF7). When the code is close to the candidate value, the seven-point values must be estimated directly.

<a name="s325"></a>

## 325. From one exceptional drop to several

<a name="s325-00"></a>

We prove the following assertions item by item. For a finite set $\mathcal S$ satisfying (AG1) and any nested projections $P_j$, $\operatorname{rank}P_j=j$, take any eight $j_v\in\mathcal S$. It is allowed that the full space projection is used in other positions. Then

$$
\mathcal B_d((P_{j_v}^{[v]})_v)\ \le\
 N(\mathbf j):=\#\{f:\Omega\to\mathbb F_2^n\ {\rm affine}:f(v)<j_v\text{  for each  }v\}. \tag{AG4}
$$

Here, the full-space projection corresponds to the threshold $d$. When the set contains only powers of two, the information set is selected greedily in increasing order of rank. Any omitted position is an affine combination of previously selected points. Labels less than its threshold constitute a subspace. Therefore, the trace product of the information set is exactly the right-hand side. If there is only one non-dyadic with the smallest threshold used, the item-by-item proof in [Sections 312](proof.md#s312)–313 applies directly, including $D/q=4$.

<a name="s325-01"></a>

### Recurrence relation

Induct on the number of distinct non-dyadic thresholds that occur. Take the largest such threshold $r=D-q$. The positions less than $r$ are called low-rank points. As long as they exist, all these thresholds are at most $q$ and $D/q\ge8$. The thresholds greater than $r$ are all non-negative power-of-two values equal to or greater than $D$.

First, consider the affine space $U$ formed by all points where the threshold is at most $r$. Once these points satisfy the constraints in the sorting count, all labels on $U$ are less than $D$. Points are selected in increasing order of threshold outside $U$ to increase the affine rank until the information set is complete. The remaining high-threshold positions can be scaled to an identity matrix while maintaining the sorting count. Specifically, if the affine rank of $U$ is 4, all large thresholds can be removed. If it is 3, $U$ is a plane, and only the point with the smallest outer rank $e$ needs to be retained. In this case, the value is the product of the four contractions of that plane by $e$. The position within the plane without a threshold is represented by the identity matrix. This decomposition is described in [Section 313](proof.md#s313) of the plane formula, and its proof applies to any four semidefinite matrices. When the affine rank is at most 2, it has been resolved using the information set. Here, the affine rank refers to the linear rank of the extended vector $(1,v)$.

<a name="s325-02"></a>

### At least three small rank points

If the small rank points form a full cube, then all other thresholds can be scaled up to the unit matrix. The sorting count remains unchanged, as the labels of each point are less than $q$. The inductive hypothesis applies to the retained small thresholds. If the small rank points form a plane, that plane and the point with the smallest rank outside the plane are retained, with its rank being $e$. The non-small thresholds inside the plane can be directly removed. The labels of the remaining three points outside the plane differ from the selected external labels by only a translation of less than $q$. This translation preserves the first $r$ labels, as well as any quadratic polynomial segment with a value not less than $D$. Therefore, the scaling is harmless. Using the inductive hypothesis in the plane, the specific method is to first replace all four terms outside the plane with the identity matrix, compare them, and then multiply by $e/d$.

<a name="s325-03"></a>

### There are exactly two small rank points

With the difference between the two points as the direction, divide the remaining six points into three pairs. For each pair, select one of the $r$ labels, or choose the smaller power-threshold value $r$. The selected labels in each pair can remain valid under translations less than $q$. If only zero, one, or two pairs appear $r$, then the two lower-rank points and two representatives from different pairs constitute the information set. Prioritize the pair containing $r$, and the power-threshold value for the remaining pair is automatically satisfied. If $r$ appears in all three pairs, retain two minor rank points and three $r$. In the quotient by the direction of the pair of small ranks, the three representatives occupy the three nonzero cosets after translation. Their XOR is therefore one of the two small-rank points. Together with that point they form an affine plane. The trace of the other minor rank point is multiplied independently. Let the two minor ranks be $a,b$. Using the three-point form of (AG3), the value is at most

$$
ab\,r^2 m_3.
$$

For the ordered projections, dividing the small projection on the plane by its trace gives the uniform mixture over the initial labels of that projection. Translating by any of these labels preserves the rank threshold on the other three positions because that threshold is a multiple of the dyadic block size. Thus every term in the mixture has the same count as the zero label. The independent point supplies its own rank as a factor, giving equality.

<a name="s325-04"></a>

### There is exactly one small rank point

Shift it to 0, denote its rank as $a$, and take $\rho=P_a/a$. If it is affine-independent with all $r$ points, then the problem is solved. For four points in the same plane, use $Z_3$ and the trace selected externally. For five points, there is exactly one plane and one point outside the plane. If the plane contains 0, use $Z_3$. If it does not contain 0, use $E$ estimation from [Section 313](proof.md#s313) multiplied by $a$. The remaining number is exactly five, six, or seven $r$ points, denoted by $a r^3 Z_k$. In all branches, the ordering projection reaches the corresponding upper bound. Thus, the induction for (AG4) is complete.

<a name="s325-05"></a>

### Return to pure state

Take the pure state coefficient matrices $T=U\operatorname{diag}(\mu)V^\dagger$ and $T_j=U_j V_j^\dagger$, where the index $j$ refers to the first $j$ columns. There is also $T=\sum_{j\in\mathcal S}(\mu_{j-1}-\mu_j)T_j$. [Section 312](proof.md#s312) expands $F_2$ into eight independent truncated matrix elements, each multiplied by an eight positive difference product. By Cauchy–Schwarz, the absolute value of each matrix element does not exceed the geometric mean at the left end of (AG4) after substituting $U_j U_j^\dagger$ and $V_j V_j^\dagger$ on both sides respectively. Thus, the real part does not exceed the sorted count. Summing these gives (AG2). The added higher bits are all zero in the valid labels, so the count is independent of $n$.

<a name="s346"></a>

## 346. Credit from two low-rank truncations

<a name="s346-00"></a>

Using the notations from [Sections 312](proof.md#s312) and 324. $\Omega=\mathbb F_2^3$, $|\mathcal A_d\rangle$ represent the unnormalized form of all affine labeled tensors. $\mathcal B_d$ is the eight-factor matrix element of this vector, which is conjugated term by term on one of the parallel planes. When a positive operator is input, this value is non-negative and monotonically increasing term by term. The coefficient matrix is expanded according to Schmidt truncation, with each vertex selected independently $j_v\in\mathcal S$, and the weights are $\prod_v\Delta_{j_v}$. According to [Section 312](proof.md#s312), the real part of each term is at most the geometric mean of the projection matrix elements on both sides, and thus at most their arithmetic mean. We can prove the optimal ordering state by adding the weighted sums on both sides.

The nested spectrum projection family $(P_j)$ for a fixed side. For a four-block spectral drop $r=3q$, let $P=P_r$. Using the six-point moment $V$ of (AF4), and $Z_k$ from [Section 324](proof.md#s324). Abbreviated as $G=Z_3$. In $Z_k$, a density matrix of any density is placed at one position $\rho$. The remaining $k$ positions are filled with $P$, and empty positions use the identity matrix. The four points of $G$ must be coplanar. For $k=5,6,7$, there is a $Z_7\le Z_6\le Z_5$ relationship based on positional inclusion. Let it be

$$
M=5/9,\qquad L=7/9,\qquad N=17/27 .
$$

Theorem 36.1 gives $G\le L$. [Sections 313](proof.md#s313) and 324 show that the rank values of six, seven, and eight points in the ordered state, divided by $r^4$, are respectively $N,M,M$. When one of the ranks $r$ is changed to $j\le q$, the ordering value is only multiplied by $j/r$.

<a name="s346-01"></a>

### Lemma 37.2

For each fixed $P$, at least one of the following two conclusions holds.

- For all $\rho$, and the position is $Z_5\le N,\ Z_6,Z_7\le M$.

- There exists a constant $v_0,h_0,z_0$ independent of $\rho$ and position, satisfying

$$
\begin{gathered}
 V\le v_0<M,\qquad G\le h_0<L,\qquad Z_5\le z_0<N,\qquad z_0\ge M,\\
 (z_0-M)^2<\frac{12}{7}(M-v_0)(L-h_0).
 \end{gathered}
 \tag{AI3}
$$

Start by deriving the theorem from the lemma. According to the item-by-item induction in [Section 342](proof.md#s342), the only permutation that needs to be combined is one where a certain four-block point $r$ appears at least five times, and exactly one position has a rank less than $r$. If $r$ appears only five times, both conclusions of the lemma lead to $Z_5\le N$, so this case can also be solved item-by-item. Specifically, when two small-rank points appear, [Section 325](proof.md#s325) only uses the planar bound $G\le L$. At least three small rank points, if arranged in a plane, require at most four small positions for the recurrence. If arranged in all space, the recurrence retains all positions below each smaller threshold. Thus, no new exceptions arise from the excluded arrangements mentioned above. Single-point bounds of eight or more are provided by Theorem 35.2.

<a name="s346-02"></a>

### Grouping

For each of the four blocks $r$ with an earlier drop point, all positions greater than $r$ and the specific threshold are fixed, requiring $n=7$ or 8 remaining positions. At this $n$, zero, one, or two positions are allowed to take any actual threshold less than $r$, while the rest take $r$. $r$ appears at least five times in each group, so a permutation belongs to at most one group. All items that need to be merged have been included. The threshold greater than $r$ is at least $D$, because if it is not a power of two, its own condition (AI1) requires the block size to be at least $r$. The remaining points form the whole space, so the sorting count remains unchanged after removing the high threshold. For projection items, these factors are amplified to an identity matrix.

<a name="s346-03"></a>

### Two small points

If the two small threshold values are $a,b$, and the position difference is $u$, then the remaining six positions are divided into three pairs with a difference of $u$. There is at most one empty point, so each pair can select one representative $P$. The alternation of the three representatives constitutes one of the small rank points, and any one of them can be chosen as desired, since at least one pair allows for exchanging representatives. After ignoring the remaining positions, the trace of the plane matrix element multiplied by another small projection is obtained. For the second conclusion, this yields

$$
\mathcal B_d\le ab\,r^2 h_0,\qquad
 \mathcal B_{\rm sorted}=ab\,r^2 L .
 \tag{AI4}
$$

During sorting, both small labels are less than $q$. By translating according to their difference, the first $r$ labels are preserved. Thus, removing the partners does not cause any loss. The first conclusion can be replaced by $L$ instead of $h_0$.

<a name="s346-04"></a>

### Quadratic expression

The first conclusion ensures that each element within the group has an upper bound. Under the second conclusion, the definition does not impose an upper limit.

$$
\eta=\sum_{j<r} j\Delta_j/(r\Delta_r).
$$

The difference between the sorting value and the actual value is divided by the common high threshold weight and $r^4\Delta_r^n$. The term for a zero small position is at most $V$, as it can be further amplified to a six-point term where two defects are on opposite sides. A small position is controlled by a single point boundary, and two small positions are denoted by (AI4). Thus, the normalized difference is at least

$$
(M-v_0)-n\eta(z_0-M)+\binom n2\eta^2(L-h_0).
 \tag{AI5}
$$

The sum of two small thresholds independently yields $\eta^2$, including the case where they are equal. Due to $4\binom n2/n^2\ge12/7$, the discriminant of (AI3) is strictly negative, hence the entire set of losses is strictly negative.

<a name="s346-05"></a>

### Equality

For any four blocks $r$ with earlier spectral drops, there exists a set of $n=8$. If a second conclusion occurs on either side, the sum cannot be equal. Therefore, when equality holds, the first conclusion occurs on both sides at these points. All arrangements then regain itemwise bounds, and these bounds must be equal itemwise. [Section 326](proof.md#s326) uses flat endpoints to transform the highest truncation into a standard form, and then proceeds downward using the necessity of the same block for the two small truncations. This proof only requires taking equalities term by term, flat endpoints, and the intervals of $j\le q$, thus yielding all equalities in (AI2). The reverse holds by Clifford invariance.

<a name="s347"></a>

## 347. Common notation and sufficient rational bounds

<a name="s347-00"></a>

The following proves Lemma 37.2. The moment estimates used are reiterated. For a detailed derivation of the pairings, see [Sections 313](proof.md#s313) and 327. Take the Pauli label $i$, and write

$$
c_i=\operatorname{tr}(PW_i)/r,\quad b_i=\operatorname{tr}(\rho W_i),\quad
 \pi_i=(r/d)c_i^2,\quad E=\frac rd\sum_i c_i^4,\quad
 G=\sum_i\pi_i c_i b_i .
$$

$\pi$ is a probability distribution. When paired along the difference between two empty points, $P^\sharp=P$ or $\bar P$ is taken depending on whether the two empty points are on different surfaces.

$$
u_i=\operatorname{tr}(PW_i P^\sharp W_i)/r,\qquad
 v_i=\operatorname{tr}(\rho W_i P^\sharp W_i),\qquad
 \langle h\rangle=(dr)^{-1}\sum_i h_i .
$$

The two functions take values in $[0,1]$, and their parenthesized values are both 1. From (AF4) and (AG6), we obtain

$$
E=\langle u^2\rangle,\qquad G=\langle uv\rangle,\qquad
 Z_5=\langle u^2v\rangle\le E,\qquad \langle u^3\rangle\le V .
$$

The last formula is an equation at $P^\sharp=P$. In another case, it is obtained by taking the absolute value of the transpose symbol in the sum of cubes. The two directions of Cauchy–Schwarz yield

$$
G^2\le Z_5,\qquad Z_5^2\le\langle u^3\rangle\langle uv^2\rangle\le VG .
 \tag{AI6}
$$

<a name="s347-01"></a>

### Measurement coordinates

Take $s=r/D=3/4$. According to [Section 314](proof.md#s314), the commuting group $H$ is generated using all $c_i^2>1/2$ labels, let

$$
g=D|H|/d,\qquad B=sg,\qquad \mathcal C=H^\perp .
$$

Let $\mathcal C$ be the Pauli labels commuting with $H$. Conjugate $H$ by a Clifford to $Z$ characters on ancillary qubits and rewrite the pairing in these coordinates. Paulis in $\mathcal C$ do not flip the ancillary qubits. Write $P/r$ for the ancillary observable being measured and $p$ for its distribution, translating a maximum to zero. Set

$$
x=p_0=1-t,\qquad C=\sum_i p_i^2,\qquad J=\sum_z(p*p)_z^2,\qquad
 R_0=\min(t,0.147).
$$

Here, $*$ denotes the XOR convolution, and all decimals are considered rational numbers. According to (AF8)–(AF10), the contribution of the fourth-order sums in $Bx\le1$, $\pi(H)=BC$, and $H$ is $BJ$. For $z\ne0$, there is $(p*p)_z\le 2xR_0$, and the probability of each non-main label is at most $R_0$. Thus

$$
x^2\le C\le x^2+tR_0,\qquad
 J\le C^2+2xR_0(1-C),\qquad
 E\le E_0:=\tfrac12+B[C^2+2xR_0(1-C)-C/2].
 \tag{AI7}
$$

Outside $\mathcal C$, $u_i,c_i^2\le f$, where $x\ge1/2$ may be replaced by $\min(1/2,4tx)$, otherwise $1/2$ is used. $f$ is sometimes relaxed in the following text. The case of newly added generators will be specified separately in $f$.

<a name="s347-02"></a>

### Upper Bound Table

[Sections 348](proof.md#s348)–353 will prove that, except for the cases where the first conclusion of the lemma is directly obtained, it must fall on at least one row of the following table. When $g=1/2$ and $t\le0.14$ appear in the table, $c=\max_{i\notin H}|c_i|$ occurs. The letter G denotes $h_0$ derived from $G^2\le Z_5$, and the letter Z denotes $z_0$ derived from $Z_5^2\le VG$. The rest can be estimated directly.

| Row | $g$ | $t$ Interval | $c$ Range | $v_0$ | $h_0$ | $z_0$ | Conversion |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | $1/2$ | $[0,.04]$ | $\le.67$ | .502 | .744 | .6112 | Z |
| 2 | $1/2$ | $[0,.04]$ | $[.67,.68]$ | .508 | .751 | .595 |  |
| 3 | $1/2$ | $[0,.04]$ | $\ge.68$ | .532 | .751 | .587 |  |
| 4 | $1/2$ | $[.04,.06]$ | $\le.67$ | .516 | .740 | .600 |  |
| 5 | $1/2$ | $[.04,.06]$ | $[.67,.68]$ | .528 | .740 | .595 |  |
| 6 | $1/2$ | $[.04,.06]$ | $\ge.68$ | .536 | .740 | .587 |  |
| 7 | $1/2$ | $[.06,.08]$ | Any | .519 | .750 | .595 |  |
| 8 | $1/2$ | $[.08,.10]$ | Any | .503 | .761 | .591 |  |
| 9 | $1/2$ | $[.10,.12]$ | Any | .488 | .768 | .589 | G |
| 10 | $1/2$ | $[.12,.14]$ | Any | .476 | .7685 | .5905 | G |
| 11 | $\le1/4$, or $1/2$ | The former is arbitrary, the latter $[.14,.5]$ | Any | .464 | .7665 | .5965 | Z |
| 12 | 1 | $[.07,.09]\cup[.10,.185]$ | Any | .535 | .761 | .578 | G |
| 13 | 1 | $[.09,.10]\cup[.185,.5]$ | Any | .515 | .765 | .584 | G |

Appendix AI2 verifies the conversions for each row (AI6) and (AI3). The minimum discriminant compares the margin, that is, the right end minus the left end in the second row of (AI3), which is $1067/221484375$.

<a name="s332"></a>

## 332. Auxiliary labels and complementary information sets

<a name="s332-00"></a>

Below, [Section 331](proof.md#s331) applies to arbitrarily large registers. Since the density matrix of the expression with respect to vertex 0 is linear, only the pure state $|\psi\rangle$ is needed. It is divided into two orthogonal components depending on whether the auxiliary label is zero, with a norm of $\alpha,\beta$ and $\alpha^2+\beta^2=1$. $\Pi_0,\Pi_1$ represents the principal block projection and its complement, respectively. Let $a=\sqrt t$ be denoted as follows. We will prove

$$
Z_k\le
 \alpha^2[p_k(w+t)+A_k(a)]+2\alpha\beta\,B_k(a)+\beta^2 C_k(a) . \tag{AG19}
$$

The direction of the zero component can be chosen arbitrarily. All conjugate projections are used in their original positions.

| $k$ | $A_k$ | $B_k$ | $C_k$ |
| --- | --- | --- | --- |
| 3 | $4a^4$ | $4a^3+7a^4$ | $3a^2+22a^4$ |
| 5 | $6a^4+23a^6$ | $4a^3+2a^4+12a^5+47a^6$ | $a^2+14a^4+125a^6$ |
| 6 | $6a^4+44a^6$ | $4a^3+18a^5+81a^6$ | $13a^4+205a^6$ |
| 7 | $14a^4+42a^6$ | $7a^3+21a^5+77a^6$ | $7a^4+174a^6$ |

<a name="s332-01"></a>

### Marking

In the two sets of affine labels for rows and columns in $\mathcal B_d$, the auxiliary part records whether each position is non-zero. There are four cases for $00,01,10,11$ on both sides of vertex 0, and $01,10$ is its conjugate. In $M$, positions can be inserted leftward with $\Pi_i$, rightward with $\Pi_j$, or not inserted on either side for the time being. Each block is of the form $L_v=E_v P^{[v]} F_v$, where $E_v,F_v\in\{I,\Pi_0,\Pi_1\}$... The empty points always correspond to the identity matrix, hence the two affine labels must be equal there. If both labels for vertex 0 and $M$ are zero, the principal term of [Section 331](proof.md#s331) is obtained. For $k\ge5$, these points span the entire space, and the auxiliary coordinates of the two mappings are always zero. For $k=3$, only the coordinates in the plane must be zero. The remaining free factors correspond to $d$, and after normalization, it still yields the same principal term.

<a name="s332-02"></a>

### Estimation of Two Information Sets

Select a set of linearly independent points $I,J$ of size $b=3$ from $M$. If $k=3$, then take $b=2$. After adding the vertex 0 to each, an information set is obtained. At $k=3$, an additional point outside the plane is needed. Let $S,T\subseteq M$ be the non-zero positions known for the current row and column. The corresponding terms, after division by the specified denominator and the norm of the two components of the vertex 0, have an absolute value at most $a^N$, where

$$
N=|(I\mathbin{\triangle}J)\cap(S\cup T)|
     +|I\cap J\cap S|+|I\cap J\cap T| . \tag{AG20}
$$

Indeed, $L_v$ can be expressed as the product of two contractions. When only $I$ is selected, the entire $L_v$ is placed on the left. When only $J$ is selected, it is placed on the right, with the identity matrix on the other side. When both sets are selected, $P^2=P$ divides them into $E_v P^{[v]}$ and $P^{[v]}F_v$. When neither set is selected, they can be assigned arbitrarily. The rank-one operator corresponding to the unit norm direction of vertex 0 is also divided into two rank-one factors with Hilbert–Schmidt norm 1. Using Cauchy–Schwarz for the left and right tensors, the two positive operators obtained are expected to be bounded by the trace product on two information sets respectively. For a unilateral selected position, as long as either side is $\Pi_1$, the square of its Hilbert–Schmidt norm is at most $rt$. The positions in bilateral selection are calculated separately according to their respective markers. When no markers are present, the upper limit is $r$. There are exactly $b$ such factors on each side, and after normalization, this equals (AG20). The largest $N$ among all $I,J$ can be taken.

<a name="s332-03"></a>

### Completeness of enumeration

For $k=3$, a four-unit matrix on the opposite side causes two sets of mappings to differ by a common translation in the current plane. The row labels are given by three free auxiliary vectors and their XOR, plus the translation, totaling four vectors. The first three can be placed in three-dimensional space, and the translation requires only one dimension, so all complete labels can be enumerated directly. For $k=5,6,7$, taking $M=\{3,\ldots,7\},\{2,\ldots,7\},\{1,\ldots,7\}$ as an example, the labels are represented in binary. Linear transformations allow such numbering, without requiring the conjugate planes to be fixed simultaneously. The values in the three directions of any affine mapping can be placed in three-dimensional space, and the constant term lies within them or is represented by the fourth basis vector. Separate markers are generated on both sides. If there is a null point, the zero and non-zero states on both sides at that point must be identical. If there are two null points, the equality relationship between these two values on both sides must also be consistent. This is a condition that must be satisfied for a real mapping. Even if markers that cannot be achieved by a single register are listed, it only relaxes the upper bound.

<a name="s332-04"></a>

### Combined Calculation

Under each type of vertex 0, all feasible marking pairs are first placed. For the current list, the intersection of the two sets of markings yields known non-zero positions. The maximum $N$ is selected according to (AG20). If all markings in the list are identical, a single $a^N$ is recorded. The processing can also terminate when $k\ge5$ and $N=6$ are both present. Otherwise, first sort the positions by row number in ascending order, then by column number in ascending order, and divide the positions with different markings into two groups. Recursive processing is performed on these groups. This step is valid because each node fixes only the zero or non-zero conditions of previous branches, and all unfixed matrix entries remain as the identity matrix. Markers common to the current list can be inserted directly, and the consistency of empty positions is ensured by the identity matrix. Therefore, when stopping prematurely, the estimate refers to all matrix elements, without the need to multiply by the remaining number of markers. The zero-main term is listed separately. AG2 yields all integers in the table.

<a name="s349"></a>

## 349. The principal block and two group sizes

<a name="s349-00"></a>

First, consider $x\le1/2$. From (AI7), there is $C\le0.324$. Therefore, (AG10) yields $Z_5\le1/4+3C/4<5/9$, and thus the first conclusion of the lemma holds. Here, $C\le x^2+0.147(1-x)$ is used, and its right-hand side attains its maximum value at the endpoints in $[0,1/2]$. If $g\ge4$ then $x\le1/(sg)\le1/3$ is already included. Assume $x\ge1/2$ exists.

<a name="s349-01"></a>

### $g=2$

At this point, $B=3/2,\ 1/3\le t\le1/2$. In (AI9), a large upper bound is taken for all nonprincipal and Spherical harmonics, yielding

$$
E_c\le BC^2+(1-BC)\max\{(2/3-x)^2+0.147t,\ 2x\cdot0.147\}.
$$

Substituting into row 3 of (AI8), $a=1/4$. The double group verification in Appendix AI1 has $Z_5<5/9$ in both branches and $C=x^2,x^2+0.147t$. Since the right-hand side is convex with respect to $C$, the same holds for the middle case.

<a name="s349-02"></a>

### $g=1,\ t\le0.07$

Using $w=1/3,\ a=\sqrt t$ from [Sections 331](proof.md#s331)–333, at this point, $(w+t)/(1+w)\le1/3$ required for (AG18) is established. To avoid confusion with (AI8), the square root is denoted as $a$ only in this section. According to (AG19), the two diagonal elements of the matrix obtained by subtracting the quadratic form from the target $m_k$ are $t d_k,e_k$, and the absolute value of the off-diagonal elements is $a^3 b_k$, where

$$
\begin{array}{c|ccc}
 k&d_k&e_k&b_k\\ \hline
 5&7/3-37t/3-16t^2&17/27-t-14t^2-125t^3&4+2a+12t+47a^3\\
 6&5/3-13t-31t^2&5/9-13t^2-205t^3&4+18t+81a^3 .
 \end{array}
 \tag{AI11}
$$

AI1 checks $d_k,e_k,d_ke_k-t^2b_k$ on $0\le a\le0.265$ and all are positive. Due to $0.265^2>0.07$, the matrix is semidefinite, yielding $Z_5\le N,\ Z_6\le M$. Then $Z_7\le Z_6$ is used.

<a name="s349-03"></a>

### $g=1,\ 0.07\le t\le1/2$

In (AI10), use $L_0=tR_0,\ N_0=2xR_0$. In the first line of (AI8), replace $E$ with $E_0$. For the interval of $t\le0.147$, use $R_0=t,\ f=4tx$, and for the remaining intervals, use $R_0=0.147,\ f=1/2$. The table below lists all parameters; $\lambda$ is used only in $V$.

| $t$ Interval | $\lambda$ | $E_c^{\rm ord}$’s upper bound | $V$ Upper bound |
| --- | --- | --- | --- |
| $[.07,.09]$ | .50 | (AI10) | .535 |
| $[.09,.10]$ | .50 | (AI10) | .515 |
| $[.10,.147]$ | .40 | (AI10) | .535 |
| $[.147,.185]$ | .375 | (AI10) | .535 |
| $[.185,.27]$ | .27 | (AI10) | .515 |
| $[.27,.31]$ | .15 | (AI10) | .515 |
| $[.31,.37]$ | 0 | (AI10) | .515 |
| $[.37,.50]$ | 0 | $C$ | .515 |
| $t$ Interval | $Z_5$ The inequality used | $Z_5$ Upper bound |
| $[.07,.09]$ | (AI8) The second line | .578 |
| $[.09,.10]$ | (AI8) The third row | .584 |
| $[.10,.147]$, $[.147,.185]$ | (AI8) The third row | .578 |
| $[.185,.305]$ | (AI8) The third row | .584 |
| $[.305,.50]$ | $Z_5\le E_0$ | .584 |

Each time using (AI10), take the three candidate values of $b$ and set the difference term to zero or $s M_0(M_0-b)$. Only six polynomials are needed, and one of them must be the upper bound used. For each branch, the right-hand side is convex with respect to $C$, so only $x^2,x^2+tR_0$ needs to be substituted. When using (AI8) in the second line, $V_c$ is affine, and $0,x$ is substituted. In the third row, remove the positive denominators $1-a$. AI1 provides a rigorous verification of two tables, which yields lines 12 and 13 of [Section 347](proof.md#s347).

<a name="s321"></a>

## 321. A chain of stabilizer codes from an optimal state

<a name="s321-01"></a>

### Optimal Value

In [Section 312](proof.md#s312), the plane branch multiplied by $er^3$ is used with $E\le E_*$. The six-, seven-, and eight-point branches are each multiplied by $r^4$, and the upper bound of $V,W,Y$ is applied respectively. Each amplification in the sorted state is lossless. Therefore, the real part of each mixed matrix element does not exceed $N(\mathbf j)$, and the sum yields (AF2).

<a name="s321-02"></a>

### High-order Truncation

If the optimal value is achieved, since all expansion coefficients are strictly positive, the real part of each matrix element must reach its counting upper bound. In particular, when all eight positions are equal $j\in\mathcal S$. This indicates that the quartic Pauli moment of $|T_j\rangle/\sqrt j$ reaches the flat ordering state value. When $R=r$, all equalities are directly derived from Theorem 33.1. Now let $R>r$, and then $R$ is a square of the power of two. For any power-of-two rank $j$ the ordered flat state is a stabilizer state, giving $F_2=1$. Conversely, the sum of squared Pauli expectations of a pure state equals the full dimension. Equality to 1 in the normalized fourth moment forces every nonzero expectation to have modulus 1. The corresponding signed Paulis fix the state and commute pairwise. Their number equals the full dimension, so the state is a stabilizer state.

Apply the bipartite stabilizer normal form of [Section 160](proof.md#s160) at the largest rank $R$. By local Cliffords and an overall phase make $T_R$ the diagonal identity embedding on the first $R$ coordinates. All smaller truncations still satisfy $T_j=P_j T_R$ and $P_j\le P_R$. They are therefore nested orthogonal projections in common coordinates of dimension $R$. Here, the local transformation acts on the coefficient matrix as $Z\mapsto A Z B^{\mathsf T}$, so the transformation for $V$ is $\bar B$. This ensures that the pairing of the two truncated frames is preserved simultaneously.

<a name="s321-03"></a>

### Common code chain

At power-of-two rank $j$ the reduction of a stabilizer state is proportional to a stabilizer code projection. Indeed the partial trace of the stabilizer average retains only elements acting as the identity on the other side. Hence $P_j$ is a stabilizer code projection. For $j=r$, by Theorem 33.1, the flat endpoint on the first side yields the reduction matrix $P_r=P_D-P_q$, where $P_q\le P_D$ is the stabilizer code. Even if $D$ is not a spectral drop, this intermediate code must be included in the chain.

In fact, any stabilizer code containing $P_r$ also contains $P_D$. Take the stabilizer of any specified symbol in the former. If it is anti-commuting with a stabilizer of $P_D$, then the image of $P_D$ is sent to the orthogonal space, which contradicts the fixation of $P_r$. Otherwise, it is a logical Pauli operator or a scalar in $P_D$. In the non-scalar case, the dimension of each eigenspace is $D/2$, but $r>D/2$. Therefore, it can only be the identity on that code. The conclusion follows from the intersection of all generators. Thus, $P_q,P_D$ and the projections of all quadratic spectral drops indeed form the same chain, and they are equal when their rank is the same.

<a name="s321-04"></a>

### At the same time, normalize

Discard the fixed zero qubits outside the $R$-dimensional subspace. The codes inside it remain stabilizer codes. The signed stabilizer group of a smaller code contains that of the larger one, and the quotient is a commuting subgroup of the logical Pauli group. Extend the generators successively so that every subgroup is generated by an initial segment of one ordered list. Extend to a symplectic basis to send these generators simultaneously to high-bit $Z$ and use $X$ to correct signs. Thus, each code becomes the corresponding initial coordinate space. Finally, only the high $\log_2(D/q)$ bits of the $q$ block in the $D$-dimensional label are flipped. All codes with rank at least $D$ remain unchanged, and the $q$ codes are sent to the last $q$ coordinates in $D$, so $P_r$ precisely becomes the projection of the first $r$ coordinates. Apply the entrywise conjugate Clifford on the other side. Both operations can act as the identity on extra qubits fixed at zero. This simultaneously normalizes all $T_j$, giving $\phi_\mu$ upon composition. Conversely, a Clifford permutes signed Paulis and hence preserves $F_2$. This proves Theorem 34.1.

<a name="s326"></a>

## 326. Recursive equality and a common affine block

<a name="s326-00"></a>

If (AG2) is equal, then the real part of each term in the expansion reaches the sorted count, since all coefficients are strictly positive. In particular, when all eight truncations take $R$, $|T_R\rangle/\sqrt R$ achieves the optimal flat spectrum value. When $R$ is a power of two use the bipartite stabilizer normal form. Otherwise use the flat endpoint of Theorem 33.1 in [Section 299](proof.md#s299). In either case local Cliffords and an overall phase take $T_R$ to the diagonal identity embedding on the first $R$ labels. Since $T_j=P_jT_R$ and $P_j=U_jU_j^\dagger\le P_R$, all $T_j$ in these common coordinates are nested projections. When the dimensions on both sides are different, one can first take the minimal quadratic space containing the first $R$ labels for each side, and the high positions fixed at zero can be ignored. Thus, all (AG4) constructed from actual spectral drops become equal.

Now we prove that any such projection family can be simultaneously reduced to a Clifford. For each $j$, a similar octuple truncation is applied. The projection corresponding to the square $j$ is a stabilizer code, since $|P_j\rangle/\sqrt j$’s $F_2$ equals 1, and its reduced state is proportional to the stabilizer code projection. See [Section 321](proof.md#s321) for details. If all ranks are powers of two, the nested stabilizer code can be standardized simultaneously. Otherwise, take the largest non-dyadic $r=D-q$. By Theorem 34.2,

$$
P_r=P_D-P_q,\qquad P_q\le P_D .
$$

Here, $P_D,P_q$ temporarily refers to the two stabilizer codes used in $P_r$, while $P_q$ is a removed code and should not be confused with small truncated codes of the same rank. Any large stabilizer code containing $P_r$ must contain $P_D$, due to $r>D/2$. A non-standard logical Pauli operator on $P_D$ cannot fix so many internal dimensions. Through simultaneous standardization in [Section 321](proof.md#s321), all large truncations are reduced to initial stages, and the blocks removed from $P_D$ fall under the last $q$ labels.

If there is a small truncation, take the largest one, denoted as $A$, with rank $a\le q$. Place $A$ in two positions, and $P_r$ in the remaining six positions. These six points form a full cube, and all factors are diagonal, so the row and column mappings for the sum are identical. Fix the labels $x,y$ in two positions, and the item is weighted according to $A_{xx}A_{yy}$. The two labels are located in the first $r$ coordinates. In each of the remaining three pairs, select one representative. The labels within each pair differ by $x+y$. The sum of the values of the three representatives equals a small rank point, denoted as $x$. Ignoring the partners of the representatives, the number of valid choices is $r^2 m_3$, which is independent of $x$.

When $x,y$ lie in the same block of size $q$, the count is unchanged. If the blocks differ, choose any label $z$ from the deleted block and put $u=z+x+y$. Then $u$ is in the retained block. The three representatives $(u,x,u)$ are admissible, but the first partner is exactly $z$, so the count decreases strictly. By overall equality, all $A_{xx}>0$ labels must be in the same block. Semi-positivity ensures that the diagonal elements equal to zero result in zero, thereby making the entire $A$ and all its smaller truncations reside in this block.

In the binary quotient space of $D/q$ blocks, the retained block is transferred to the first block using an affine transformation with a fixed deletion point. This transformation can be implemented by a Clifford operation acting only on the block indices, while all larger initial segments are preserved. The small projection family continues to satisfy all actual truncations at the first $q$ labels, since when all eight positions belong to the block, the block indices of the matrix affine mapping are always zero. Recurse on the small projection family and apply the obtained Clifford only to lower levels. This preserves the larger projection, completing the simultaneous standardization. For the opposite side, simply conjugate each term with the corresponding Clifford to arrange them in order $T_j$. The reverse operation, represented by Pauli, only changes the order and sign under the action of Clifford, yielding all equal states.

<a name="s374"></a>

## 374. Self-convolution and dyadic truncations

<a name="s374-01"></a>

### Abstract

Convolve one quantum state with two copies of a second state, with only an upper bound on the largest eigenvalue of the repeated input. What is the maximum sum of the largest $p$ eigenvalues of the output? For each power of two $p$ we derive a formula, with the same pair of inputs attaining all these bounds simultaneously. The answer depends on the remainder when the effective rank parameter of the repeated input is divided by $p$. We prove by first dealing with a class of Pauli channels, selecting measurements between two commuting groups, and then combining blocks with nearly full-rank results into projections. The computer-aided part involves only three dimension-independent two-variable rational polynomial comparisons.

Let $d=2^n$, $\mathcal P_d=\{I,X,Y,Z\}^{\otimes n}$. Each Hermitian Pauli operator has only one representative. The density matrix is a positive semidefinite matrix of trace one, and the positive contraction satisfies $0\preceq B\preceq I$. Define

$$
K_d(\sigma,B,B)=\frac1d\sum_{W\in\mathcal P_d}
   \operatorname{tr}(\sigma W)\operatorname{tr}(BW)^2 W,\qquad
 \Phi(\sigma,A,B,B)=\operatorname{tr}\big(AK_d(\sigma,B,B)\big).
 \tag{AL1}
$$

For $B=r\tau$ and density matrices $\sigma,\tau$, the operator $K_d(\sigma,\tau,\tau)$ is the transpose of a triple convolution. See [Bu, Gu and Jaffe, Proposition 13](references.md#r265). The transpose does not change the spectrum. For four positive semidefinite inputs, $\Phi$ is non-negative and monotone in each argument in the positive semidefinite order, since $d^{-2}\sum_W W^{\otimes4}$ is a projection. The Pauli multiplication phases have fourth power one, so this average is a group projection. After replacing one of the four positions with an identity matrix, $\Phi$ equals the product of the traces of the remaining three positions.

<a name="s374-02"></a>

### Theorem 40.1 (A sharp mixed-moment bound)

Take a power of two $1\le p\le d$ and a real number $0\le r\le d$. Let $\sigma$ be an arbitrary density matrix and $A,B$ positive contractions with $\operatorname{tr}A=p,\ \operatorname{tr}B=r$. Write

$$
s=r/p,\qquad m=\lfloor s\rfloor,\qquad \theta=s-m,\qquad u=r-mp .
$$

Then

$$
\Phi(\sigma,A,B,B)\ \le\ m p^2+u^2
   =pr-u(p-u).
 \tag{AL2}
$$

Equality is attainable for every admissible choice of parameters. No commutation or support condition is imposed on the inputs. [Sections 375](proof.md#s375) and 380 provide the criteria for all equalities. By taking $\sigma=A/p$ and restricting $p\le r\le2p$, the upper bound from [Section 367](proof.md#s367) is restored. The new formulation allows independent selection of $\sigma$, and there are no restrictions on $r\le 2p$.

<a name="s374-03"></a>

### Corollary · 40.2 (Ky Fan sums)

Let $0<r\le d$, $\|\tau\|_\infty\le1/r$. Denote the eigenvalues of the convolution output arranged in non-increasing order as $\lambda_1,\ldots,\lambda_d$. In the above $\sigma,\tau$,

$$
\max\sum_{i=1}^p\lambda_i
   =\frac{mp^2+u^2}{r^2}
   =\frac pr-\frac{u(p-u)}{r^2}
 \qquad (p=1,2,4,\ldots,d).
 \tag{AL3}
$$

In fact, under the output eigenbasis, the diagonal elements of the rank $p$ projection lie at $[0,1]$, and their sum is $p$. Therefore, the maximum value obtained by tracing the pairing is the sum of the first $p$ eigenvalues. Substituting $B=r\tau$ into (AL2) yields an upper bound. For $p<r$ and $u\ne0$, (AL3) strictly improves only when constrained by the largest input eigenvalue $p/r$.

<a name="s374-04"></a>

### Simultaneous attainment

Take $\sigma=|0\rangle\langle0|$. Let $B$ be the diagonal elements on the computational basis, filled from left to right with $\lfloor r\rfloor$ ones, a possible fractional entry, and several zeros, denoted as $b_x$. $A$ is the projection of the first $p$ coordinates. At this point, $K_d(\sigma,B,B)$ is a diagonal matrix, and the $h$ term is $\sum_x b_x b_{x+h}$, where addition follows bitwise XOR. This stems from the orthogonal character of the diagonal Pauli characters. Summing up $0\le h<p$, the sum of squares of the mass in each continuous aligned block of length $p$ equals $mp^2+u^2$. Thus, the same pair $\sigma,\tau$ yields equality for all powers $p$. For example, when $d=8,\ r=5$, the eigenvalues are $(5,4,4,4,2,2,2,2)/25$, the sum of the first two is $9/25$, and the sum of the first four terms is $17/25$.

<a name="s376"></a>

## 376. Two mass distributions for a commuting measurement

<a name="s376-00"></a>

The following proves Theorem 40.3. Only the input of $T\ge s-f$ needs to be studied. Let $b_i=\operatorname{tr}(BW_i)/p$. Do not use $b_x$ from the diagonal example in [Section 374](proof.md#s374) here. By the two Parseval identities and (AL4),

$$
T=\frac1k\sum_i h_i b_i^2,\qquad
 \frac1k\sum_i b_i^2=\operatorname{tr}(B^2)/p\le s,\qquad
 \frac1k\sum_i h_i^2=\frac{d^2}{k}\sum_j\nu_j^2\le1 .
 \tag{AL10}
$$

Let $H$ be the subgroup generated by all labels $h_i>1/2$. (AL4) ensures that the generators are pairwise commutative, hence the whole group is commutative. For any subset of labels $J$, write

$$
F_J=\frac1k\sum_{i\in J}(2h_i-1)b_i^2,\qquad
 F_H\ge F_\Gamma\ge s-2f .
 \tag{AL11}
$$

All items removed in the first step are non-positive. In the second step, use (AL10).

Now let $J\le H$, and set $g=|J|/k$. Select a set of independent generators to denote the joint eigenspace by the symbols of their eigenvalues. The projection of each space is denoted as $\Pi_x$, where $x$ traverses the dual group $\widehat J$. Multiplication of symbols corresponds to addition of $x$. Each projection is the product of $(I\pm W_i)/2$ symbols selected. The expansion contains only identity terms that contribute to the trace, hence the rank is $d/|J|=p/g$. Definition

$$
a_x=\frac{\operatorname{tr}(B\Pi_x)}p,\qquad
 \mu_z=\sum_{j:\ \chi_{\bullet}(j)|_J=z}\nu_j,\qquad
 0\le a_x,\mu_z\le 1/g,\quad \sum_x a_x=s,\quad\sum_z\mu_z=1 .
 \tag{AL12}
$$

$\mu_z$’s upper bound arises from the fact that each fiber is a coset of $J^\perp$ with size $d^2/|J|$. Each $W_j$ in the fiber sends the block $x$ to $x+z$. Superscripts or subscripts $J$ are used below to distinguish measurements when necessary.

Place

$$
V_z^J=g\sum_x a_xa_{x+z},\qquad C_J=V_0^J,\qquad S_J=s-C_J,\qquad
 D_z^J=C_J-V_z^J=\frac g2\sum_x(a_x-a_{x+z})^2.
 \tag{AL13}
$$

Restricted on $J$, $b_i$ is, except for possible sign changes in each term, precisely the Fourier transform of $a$, and $h_i$ is the Fourier transform of $\mu$. Sign changes are solely caused by the signs between the product of generators and the convention. Due to character orthogonality,

$$
\frac1k\sum_{i\in J} b_i^2=C_J,\qquad
 \frac1k\sum_{i\in J} h_i b_i^2=\sum_z\mu_z V_z^J,\qquad
 \frac1k\sum_{i\in J} h_i^2=g\sum_z\mu_z^2,\qquad
 F_J=C_J-2\sum_z\mu_zD_z^J .
 \tag{AL14}
$$

In particular $0\le V_z^J\le C_J\le s$. Restricting to subgroups involves merging fibers and measurement blocks, and the signs of generators can be chosen in a compatible manner. After merging, $D$ does not increase, since $g$ is divided by the number of blocks in each group, and the square of the sum of the differences is at most the number of merged blocks times the sum of their squares.

<a name="s368"></a>

## 368. Two squared masses and their joint measurement

<a name="s368-00"></a>

Let $k=d/p,\ \rho=p/r,\ \kappa=2\rho-1$. Define

$$
X_i=\operatorname{tr}(AW_i)/p,\quad Y_i=\operatorname{tr}(BW_i)/r,\qquad
 T=\frac1k\sum_i X_i^2Y_i^2,\qquad M=\rho^2+(1-\rho)^2 .
$$

Pauli orthogonality and positive contraction give $|X_i|,|Y_i|\le1,\ \sum X_i^2\le k,\ \sum Y_i^2\le k\rho$. The required quantity is $T\le M$, as $\Phi=pr^2T$. Note

$$
2M=1+\kappa^2,\quad
 4M-2\rho=1-\kappa+2\kappa^2,\quad
 M-\rho/2=2(\rho-5/8)^2+7/32 .
 \tag{AK2}
$$

Take any commuting Pauli label subgroup $H$ and set $g=|H|/k$. Conjugate $H$ by a Clifford to $Z$ labels on the ancillary qubits. Measure those qubits for $A/p,B/r$ and denote the distributions by $a,b$. Translate the two independently. Let

$$
C_a=\sum_j a_j^2,\qquad C_b=\sum_j b_j^2,\qquad
 U=a*a,\qquad V=b*b ,
$$

Where $*$ denotes XOR convolution. $X,Y$ are the character coefficients of two distributions on $H$. The sign pairs used for representation have no effect on the square. Orthogonal characters yield

$$
|H|^{-1}\sum_{i\in H}X_i^2=C_a,\qquad
 |H|^{-1}\sum_{i\in H}X_i^2Y_i^2
 =\sum_j U_j V_j .
 \tag{AK3}
$$

Similarly $|H|^{-1}\sum_{i\in H}X_i^4=\sum_j U_j^2$. Each block has a dimension of $p/g$, hence $a_j\le1/g,\ b_j\le\rho/g$.

Let $N=1-C_a$ be used. If the Pauli operation flips the auxiliary label, then

$$
X_i^2\le 2N .
 \tag{AK4}
$$

When $\max a_j=x\le1/2$, it is derived from $C_a\le x$. Otherwise, the largest term is shifted to 0, and the difference is flipped to $h\ne0$. Positivity and Cauchy–Schwarz give $|X_i|\le\sum_j\sqrt{a_ja_{j+h}}\le2\sqrt{x a_h}+1-x-a_h$. The final expression is increasing with respect to $a_h\le1-x$, hence at most $2\sqrt{x(1-x)}$. Using $C_a\le x^2+(1-x)^2$ yields (AK4).

Divided into blocks according to auxiliary labels, $B_{ij}$ denotes the actual matrix blocks. $\mathcal F$ denotes all flipped auxiliary labels Pauli matrices. The off-diagonal blocks are orthogonalized in the Pauli basis.

$$
\sum_{i\in\mathcal F}Y_i^2
   =\frac{d}{r^2}\sum_{j\ne l}\|B_{jl}\|_{\rm HS}^2
   \le\frac{2d}{r}(1-b_0).
 \tag{AK5}
$$

Indeed, each non-diagonal block has at least one endpoint that is not in the main block. The sum of the square norms of all blocks where the row labels are non-zero is $\operatorname{tr}((I-\Pi_0) B^2)\le r(1-b_0)$, and the column endpoints are the same. This estimation avoids treating the flipped and unflipped parts uniformly as having the maximum coefficient.

<a name="s336"></a>

## 336. The largest eigenvalue of a triple self-convolution

<a name="s336-01"></a>

### Abstract

Let $D\ge2$ be a power of two, the register dimension of the quantum state action $d$ can be arbitrarily larger than $D$. If the maximum eigenvalue of the quantum state is at most $1/r$, and $3D/4\le r\le D$, then the maximum eigenvalue of the triple self-convolution is at most

$$
\frac{r^2-rq+q^2}{r^3},\qquad q=D-r .
$$

This upper bound can be achieved for every real number $r$. This paper also provides the equality criterion and a nearly equal estimate independent of ancillary qubits. Applied to the Pauli fourth moments of a single register, it yields a class of exact maxima on a given spectrum and all optimal matrices. Applied to the bipartite stabilizer entropy, it completes the planar term in the four-block case of [Section 324](proof.md#s324). By further combining the different terms in the eight-linear expansion, the Schmidt spectrum satisfying (AH19) and (AH21) can yield the exact minimum entropy and all optimal states.

<a name="s336-02"></a>

### Definitions

Take $d=2^n$. Let $W_i$ denote the Hermitian Pauli tensor product of all $n$ qubits. For a single bit, use $I,X,Y,Z$. The label group is $\mathbb F_2^{2n}$. Define

$$
K_d(A)=\frac1d\sum_i\operatorname{tr}(AW_i)^3 W_i,\qquad
 \Phi_d(A_0,A_1,A_2,A_3)=\frac1d\sum_i\prod_{j=0}^3\operatorname{tr}(A_jW_i).
 \tag{AH1}
$$

Thus $\operatorname{tr}(\rho K_d(A))=\Phi_d(\rho,A,A,A)$. According to Bu, Gu, and Jaffe, Proposition 13, and the convention of Equation (23) [R265](references.md#r265), the triple self-convolution of state $\tau$ is $K_d(\tau)^{\mathsf T}$. Indeed, the additional symbol for three inputs is $(-1)^{p\cdot u}$, which is precisely the Pauli transpose symbol corresponding to label $(p,u)$. Below, only (AH1) is used. All upper bounds remain the same before and after transposition.

A stabilizer code is a nonzero simultaneous eigenspace of commuting Pauli operators. A Clifford unitary preserves the Pauli group under conjugation. Conjugating all inputs by the same Clifford cancels the four signs in (AH1), making $\Phi_d$ invariant and $K_d$ covariant.

<a name="s336-03"></a>

### Theorem 36.1

Given the power of two $2\le D\le d$, take any real number $3D/4\le r\le D$, and write $q=D-r,\ w=q/r,\ s=r/D,\ m=1-w+w^2$. If $0\le A\le I_d$ and $\operatorname{tr}A=r$, then

$$
0\le K_d(A)\le r^2m I_d .
 \tag{AH2}
$$

For any density matrix $\rho$, define $G=\Phi_d(\rho,A,A,A)/r^2$, $\delta=m-G$. If $\delta<1/9216$, then there exists a stabilizer code projection $\Pi$ with rank $D$ that satisfies

$$
\frac1r\operatorname{tr}((I-\Pi)A)\le2\delta,\qquad
 \operatorname{tr}((I-\Pi)\rho)\le8\delta .
 \tag{AH3}
$$

And $G=m$ holds if and only if there exists such a code that supports $A,\rho$, and

$$
\operatorname{supp}\rho\ \subseteq\ \ker K_D(I_D-A|_\Pi)
 \tag{AH4}
$$

Established. Here, the code is sent to the subspace of fixed ancillary qubits using Clifford, and is understood on the remaining $D$-dimensional registers (AH4).

Let $A=r\tau$, and then take the maximum of $\rho$. Thus, we have

$$
\max_{\tau\ge0,\ \operatorname{tr}\tau=1,\ \|\tau\|_\infty\le 1/r}
 \|K_d(\tau)\|_\infty=\frac{m}{r}.
 \tag{AH5}
$$

For example, when $D=16$, the value of $r=12,25/2,13$ is sequentially $7/108,998/15625,139/2197$. When $r<D$, the result is strictly less than $1/r$ obtained directly from the convolution majorization. The theorem allows $q$ to be any real number, and $A$ can also have eigenvalues between 0 and 1.

<a name="s299"></a>

## 299. The two remaining orders and a unified binary spectrum theorem

<a name="s299-01"></a>

### Abstract

At order two, Open Quantum Problems E27 [R230](references.md#r230) asks whether the ordered computational basis globally minimizes stabilizer Rényi entropy for given Schmidt amplitudes. We treat spectra of unbounded rank with arbitrarily many ancillary qubits. Of four equal-length blocks, the first three share one amplitude and the fourth has any smaller value. The small-amplitude range for orders two and three needs a separate argument. We first prove that as long as a local stabilizer code captures a sufficiently large trace, the optimal solution is completely supported on that code. Then, using joint measurements of the Pauli large expectation generating group, we show that such a code exists for every competing state. Both parts provide finite certificates covering continuous parameters. After combining the previous results, the case where the smaller amplitude belongs to the entire family of $1/4,1/8,1/16,\ldots$ at all integer orders holds uniformly.

<a name="s299-02"></a>

### Theorem 33.1

Let $D,q$ be a power of two and assume $L=D/q\ge4$ and $0\le b\le1$. Take a bipartite pure state with Schmidt amplitudes consisting of $D-q$ copies of $1/\sqrt N$ and $q$ copies of $(1-b)/\sqrt N$, with zeros elsewhere, where $N=D-b(2-b)q$. The two register dimensions $R_A,R_B$ are each at least $D$ and may differ. Let $\phi=\sum_{j=0}^{D-1}\mu_j|j,j\rangle$ and $\mu_j$ be arranged in a non-increasing order using binary coordinates. For any integer $\alpha\ge2$, let $m=2\alpha$ be,

$$
F(\psi)=\frac{1}{R_A R_B}\sum_W |\langle\psi,W\psi\rangle|^m,
 \qquad M_\alpha(\psi)=\frac{-\log_2 F(\psi)}{\alpha-1}.
$$

Here, $W$ traverses the Hermitian Pauli tensor product on both sides, ignoring duplicate phases. Let $f=q/D$, $y=1-b^2q/N$, $v=2bq/N$, and $w=D/N-1$ be the corresponding operators. These operators form a unitary orbit over the entire complex nonlocal spectrum.

$$
\max F=F(\phi)=C_*:=f+(1-f)\big[y^m+w^m+(L/2-1)v^m\big]. \tag{AE1}
$$

Thus $\min M_\alpha=-\log_2(C_*)/(\alpha-1)$. The optimal states are exactly the images of $\phi$ under independent Clifford operations on the two sides, allowing a global phase.

For example, $D=8,q=2$ gives six equal large amplitudes and two equal small amplitudes. Even adding qubits on both sides and choosing new Schmidt vectors cannot improve the optimum. When $D=16,q=4,b=1$ the resulting flat spectrum has rank twelve, with $C_*=5/9$ at order two and minimum entropy $\log_2(9/5)$.

<a name="s299-03"></a>

### Proof arrangement

[Section 287](proof.md#s287), Theorem 32.1: All parameters beyond those in the following table have been covered. A closed interval is used here so that the boundary points are also reviewed. All finite terms throughout the text are exact rational numbers.

| $L$ | $m$ | $c=1-b$ | The trace threshold $\varepsilon$ used in this paper |
| --- | --- | --- | --- |
| 4 | 4 | $[0,0.30]$ | $0.083$ |
| 4 | 6 | $[0,0.22]$ | $0.064$ |

[Section 278](proof.md#s278): Hilbert–Schmidt pairing inequality (AC6) indicates that only positive semidefinite coefficient matrices of the form $M=U\operatorname{diag}(\mu)U^\dagger$ need to be controlled. For each side, two copies are taken. Their dimension is denoted as $R$. The total dimension of the pairing system is $G=R^2$, and the Pauli matrix on the second side is represented by its transpose. The pairing state of $F(M)\ge C_*$ is called a competitive state. Write

$$
A=\sqrt N\,M,\qquad n=N/D=(3+c^2)/4,\qquad S=\operatorname{tr}(A)/D=(3+c)/4 .
$$

$A$ has eigenvalues $3q$ ones, $q$ $c$ s, and zeros otherwise. If $P$ is the local stabilizer code projection of rank $D$, that is, a joint eigenprojector of several commuting Pauli matrices, is defined

$$
\ell(P)=D^{-1}\operatorname{tr}((I-P)A).
$$

[Sections 300](proof.md#s300)–303 prove that $0<\ell(P)\le\varepsilon$ implies $F(M)<C_*$. [Sections 304](proof.md#s304)–309 prove that if all $P$ satisfy $\ell(P)>\varepsilon$, then the same strict inequality also holds. Therefore, in a competitive state, there must be some $P$ satisfying $\ell(P)=0$. [Sections 178](proof.md#s178) and 283–285 will then yield the optimal value and all optimal states.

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

<a name="s290"></a>

## 290. A spectral bound on the second outcome probability

<a name="s290-01"></a>

### Lemma 32.2

On the paired state, let $T_{xy}=\operatorname{tr}(MW_x MW_y)$, and the second side be represented by the transposed Pauli matrix. Let $K$ be the local label space generated by all $|T_{xy}|>1/\sqrt2$ using $x+y$. Then the elements of $K$ commute pairwise, and

$$
H\subseteq \{(x,x+z):x\in K^\perp,\ z\in K\}. \tag{AD7}
$$

The right side has a size of $G$, so at $g=1$ it is an equality.

<a name="s290-02"></a>

### Proof

The matrix $(T_{xy})$ is the Gram matrix of $M^{1/2}W_xM^{1/2}$, and it is symmetric. If $(x,y)$ is a large expectation pair, then $(y,x)$ is also a large expectation pair. Any other large expectation pair $(u,v)$ can be exchanged with the first two pairs to yield $\langle u+v,x+y\rangle_{\rm sp}=0$, where the subscripts denote binary symplectic pairs. Moreover, $T_{uu}T_{vv}\ge|T_{uv}|^2>1/2$ exists, so $(u,u),(v,v)$ must also belong to the large expectation set. It commutes with $(x,y)$, so one of $u,v$ commutes with $x+y$, thus both exchange. The linear extension is proved. $\square$

If $g=1$, a pair of conjugate local Clifford operators is defined, then $K$ becomes all $Z$ labels for auxiliary states. Let $B=R/|K|$. According to (AD7), the coefficient matrix of the combined eigenbasis is $|i\rangle\langle j|\otimes W_z/\sqrt B$, where $i,j$ represent the auxiliary labels on both sides, and $W_z$ is the logical Pauli operator. Indeed, the group contains all auxiliary elements on both sides $Z$, and the logical parts are paired with identical labels. Let $M_{ij}$ denote the corresponding blocks, and the measurement probability is

$$
|\operatorname{tr}(M_{ij} W_z)|^2/B .
$$

Decompose $M_{ij}=A_i A_j^\dagger$ and use Cauchy–Schwarz. The maximum probability is at most $m_i m_j$, where $m_i=\operatorname{tr} M_{ii}/\sqrt B$. Therefore, the maximum probability can always be taken as the largest $m_i^2$.

If $1-t>\max(1/2,\lambda/2)$, then $B=D$. This is the Bell rank comparison in [Section 280](proof.md#s280). At this point, $\sum_i m_i=\sqrt{1-t_0}$ and $t_0=(1-f)\beta$. Let $m_0=\sqrt{1-t}$. All probabilities related to other auxiliary labels are at most

$$
m_0\big(\sqrt{1-t_0}-m_0\big)\le(t-t_0)/2 .
$$

Within the main block, $I/\sqrt N-M_{00}\succeq0$, there is no unit Pauli trace, so its probability is at most $(\sqrt\lambda-\sqrt{1-t})^2$. Summed up as

$$
p_{(2)}\le\max\{(t-t_0)/2,\ (\sqrt\lambda-\sqrt{1-t})^2\}. \tag{AD8}
$$

This estimate relies on the semidefinite property of the pairing matrix. The above block argument cannot be obtained solely from the affine mass bounds of general probabilities.

<a name="s305"></a>

## 305. Local labels, common bits and Bell factors

<a name="s305-00"></a>

Let $K$ be the local label space generated by the difference $i+j$ between the large expectation pair $(i,j)$. [Section 290](proof.md#s290) proves that all elements of $K$ commute with each other, and there is also $H\subseteq\{(i,i+z):i\in K^\perp,z\in K\}$. A reverse part is also required here. If $(i,j)$ is a large expectation pair, the transpose pair $(j,i)$ is also one. By the Gram inequality for positive matrix pairs, $(i,i)$ and $(j,j)$ are at least one of which is a large expectation pair. Adding them together yields that $(i+j,0)$ and $(0,i+j)$ are both included in $H$. Thus, $H$ contains all $K$ on both sides, with no other pure local labels.

Using the conjugate local Clifford, $K$ is transformed into the auxiliary $Z$. After fixing the auxiliary label, the residual dimension on one side is denoted as $B=R/|K|$. After eliminating the auxiliary $Z$, the remaining generators of $H$ can be written as $(i,i)$, where the logical label $i$ lies in some linear subspace. By eliminating the symplectic form of this space, using the same symplectic basis on both sides, and then implementing it via conjugate Clifford. According to [Section 160](proof.md#s160), the remaining system is divided into $a$-dimensional Bell factors, $d$ common label positions, and $u$ free positions on each side.

$$
B=a2^{d+u},\qquad g=2^{-d-2u} .
$$

A joint eigenspace specifies left-right auxiliary labels, Bell labels, and the XOR value of the common bit positions, while free bits are unrestricted. The rank of the coefficient matrix of any projection vector is at most $B$, and the multiplicity of each singular value is a multiple of $a$.

The unnormalized matrix $A$ is used below. Let $\Pi$ be the joint eigenspace projection, and $\|\Pi A\|_F^2=Nx$ be the one corresponding to the maximum probability. After fixing the auxiliary labels on both sides, the projection onto the remaining conditions can be written as a symbolic average of several left and right unitary multiplications. Thus, $\|\Pi A\|_\infty\le1$ implies that the kernel norm does not exceed that of the corresponding auxiliary block. The trace of each auxiliary diagonal block is denoted as $m_i$. Due to the Gram decomposition in $A\ge0$ and the Schatten norm Cauchy–Schwarz, the kernel norm of the block $A_{ij}$ is at most $\sqrt{m_i m_j}$. Therefore, it is always the case.

$$
nx\le B/D,\qquad x\le DS^2/(an). \tag{AE12}
$$

The second scheme uses each singular value at least $a$ times, so the sum of squares is at most the kernel norm squared divided by $a$. If $B=D$, then each $m_i\le D(S-\varepsilon)$, because fixing an auxiliary label is exactly a $D$-dimensional local code.

It can be further calculated in $u=0$. The auxiliary tag $i$ is specified together with the common bit tag $v$. The average trace of the $a$-dimensional diagonal block is denoted as $\theta_{iv}\in[0,1]$. Given the left and right auxiliary tags $i,j$, the common bit XOR value $w$, and the measurement probability of the Bell tag $z$,

$$
\frac aN\sum_v\left|\frac1a\operatorname{tr}(A_{iv,j(v+w)}W_z)\right|^2 .
$$

Each modulo square is at most $\theta_{iv}\theta_{j(v+w)}$. By Cauchy–Schwarz, the maximum probability can be achieved with the same auxiliary label, zero XOR value, and unit Bell label, in which case it is $(a/N)\max_i\sum_v\theta_{iv}^2$. If the two blocks are different, an estimate of $I-A$ can be used, and also $(1-\theta_{iv})(1-\theta_{j(v+w)})$ can be applied. This bound can also be used when the same block has no trace at $W_z$.

We use the notation

$$
T=2S,\qquad L_0=2(S-\varepsilon),\qquad X_0=2nx .
$$

When $a=D/2$ and $u=0$, the sum of all $\theta$ is $T$. If the labels of two different blocks are both computational labels for ancillary qubits and common bits, they form an affine line in the binary space. The sum of the two blocks is a $D$-dimensional stabilizer code, so the sum of the corresponding two $\theta$ is at most $L_0$.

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

<a name="s342"></a>

## 342. Combining four blocks in bipartite entropy

<a name="s342-00"></a>

This section makes use of [Sections 311](proof.md#s311)–317 and 323–333. The four-linear expansion of the single register theorem 36.2 corresponds to two different optimization problems, while the eight-linear expansion in this section does as well.

<a name="s342-01"></a>

### Theorem 36.3

Let $\mu_0\ge\cdots\ge\mu_{R-1}>0$ be the square sum and 1 Schmidt amplitude, with trailing zeros added, $\Delta_j=\mu_{j-1}-\mu_j$, $\mathcal S=\{j:\Delta_j>0\}$. Include $R$ for the last decline. It is required that $\mathcal S$ satisfies (AH19). Only for those $r=3q,\ q$ that are powers of two of the decline points, further requirements apply.

$$
\eta_r:=\frac{\sum_{j\in\mathcal S,\ j<r} j\Delta_j}{r\Delta_r}
 \le\frac1{1500}.
 \tag{AH21}
$$

On arbitrary qubit registers each of dimension at least $R$, the nonincreasing computational-basis arrangement $\phi_\mu=\sum_{j<R}\mu_j|j,j\rangle$ globally minimizes order-two stabilizer Rényi entropy for this spectrum. Its value is given by (AG2). The optimizers are precisely the images of $\phi_\mu$ under independent local Clifford unitaries and a global phase. If $r=3q$ is the first decline point, and the numerator of (AH21) is zero, then this theorem includes Theorem 35.1. The constant $1/1500$ is merely a sufficient condition.

For example, when $q\ge512$ is a power of two, it can be taken as

$$
\mu=(2,1^{[3q-1]})/\sqrt{3q+3}.
$$

Here $\eta_{3q}=1/(3q)$. Although there is only one with a large amplitude, it is twice as large as the others. For all of them, $q$.

$$
\max F_2=\frac{45q^4+120q^3+196q^2+210q+149}{(3q+3)^4}.
 \tag{AH22}
$$

In particular, the maximum value of the rank 1536 is $1036178022791/1869963909147$. The relative amplitude can also be taken as $(202^{[3]},201^{[21]},1^{[8]})$, and the drops occur at $3,24,32$. The ratio of the two four-block points is $0,1/1600$.

<a name="s342-02"></a>

### Two scenarios for one side

Let the single-point contraction in [Section 324](proof.md#s324) be $Z_k$, and $D=4q,\ r=3q$ here. Theorem 36.1 provides the unconditional $Z_3\le7/9$. Next, for $P=P_r$, we use the group from [Section 314](proof.md#s314), that is, the group generated by $|\operatorname{tr}(PW_i)/r|^2>1/2$’s Pauli operators. This is different from the group definition in [Section 338](proof.md#s338).

If it is $g=1,\ t\le1/25$ in [Section 314](proof.md#s314), then

$$
Z_5\le17/27,\qquad Z_6,Z_7\le5/9 .
 \tag{AH23}
$$

For this purpose, take $w=1/3$. At this point, $z=(w+t)/(1+w)\le0.28<1/3$ from [Section 331](proof.md#s331), thus the union‑intersection proof for (AG17)–(AG19) remains valid. Let $D_0,D_1$ as in [Section 333](proof.md#s333), and the targets are respectively $m_5,m_6$. In both cases, the polynomials for $D_0/t$ are respectively

$$
7/3-(37/3)t-16t^2,\qquad 5/3-13t-31t^2 .
$$

In this interval, all values are greater than 1, and $D_1>1/2,\ B_k(\sqrt t)\le6t^{3/2}$ is listed in the table of (AG19). Therefore, when $t$ occurs, the determinant is greater than $t/2-36t^3>0$. The zeros can be directly substituted. $Z_7$ decreases to $Z_6$ due to monotonicity.

In the remaining cases there is a uniform margin

$$
V<\frac{111}{200}=\frac59-\frac1{1800}.
 \tag{AH24}
$$

Here, $V$ is the six-point moment of (AF4). The details are in [Section 316](proof.md#s316) and Section 317. $x\le1/2$ corresponds to $V\le1/4+3\cdot0.324/4$. $x\ge1/2$ and $g=1,2$, in which outer-V1 and outer-V2 in Appendix AF1 directly verify the lower bound of $5/9-V$, and the minimum Bernstein coefficients are greater than $0.0089,0.0577$, where $g=1$ starts from $t=1/25$. $g\le1/2$, six lines in Appendix AF2 are all less than $0.554984$. The larger group satisfies $x\le1/3$.

By (AG6) and Cauchy–Schwarz,

$$
Z_5^2=\langle u^2v\rangle^2\le\langle u^3\rangle\langle uv^2\rangle\le V G .
$$

Here $0\le v\le1$, both conjugate pairs have $\langle u^3\rangle\le V$. See [Section 313](proof.md#s313). Therefore under (AH24)

$$
Z_7\le Z_6\le Z_5<0.658 ,
 \tag{AH25}
$$

Because $(111/200)(7/9)<0.658^2$. The positions of each monotonic comparison are selected according to the inclusion relationship.

<a name="s342-03"></a>

### Determine which terms need to be combined

For the eight thresholds in [Section 325](proof.md#s325), a permutation is said to require merging if there is a four-block spectral drop $r$, exactly one position has a threshold less than $r$, and at least five thresholds are $r$. Such an $r$ is unique. It should be noted that the remaining permutations can still be used individually (AG4).

According to [Section 325](proof.md#s325), handle the maximum non-quadratic threshold. If there are small rank points, their ranks are at most $q$. When there are exactly two such points, each of the three pairs has a representative, which requires only $Z_3$. This includes four cases. When there is exactly one such point, only the branches of five, six, or seven $r$ points need additional single-point boundaries. Eight or more cases are handled by Theorem 35.2, and these four-case arrangements fall under the category of cases requiring merging. When there are no small rank points, use [Section 313](proof.md#s313). If at least three minor rank points form a plane, the recursion retains at most four minor rank points. The remaining positions are replaced by the identity matrix and converted according to the off-plane trace. If they form the entire space, the recursion simply scales the original larger threshold to the identity matrix. Neither operation creates new arrangements that need to be merged at the smaller four-point regions. In the first case, the number of retained positions is insufficient, and in the second case, the positions below the smaller threshold remain unchanged. This completes the induction.

<a name="s342-04"></a>

### Combination

Fix $r$, fix the position greater than $r$ and its specific threshold, leaving $n=6,7,8$ positions. Combine all items at $n$ equal to $r$ with any one of them, or with any items of $j<r$. Each group contains at least five $r$, so the groups are disjoint, and the reference item is used only once. All large thresholds are at least $D$. As shown by (AH19), even larger nondyadic cutoffs satisfy this condition. The remaining points form the whole space, and all labels in the sorting count are less than $D$. Therefore, the large thresholds can be scaled up to an identity matrix without changing the sorting values.

For the weighted sum of one-sided projections, the common coefficient and $r^4\Delta_r^n$ at the high threshold are canceled out. The ranking values of the reference items are $17/27,5/9,5/9$ at $n=6,7,8$, and the ranking value of each modified item is a constant multiplied by $j\Delta_j/(r\Delta_r)$, as derived from the block transitivity in [Section 324](proof.md#s324). If (AH23) holds, then each item within the group has reached the required upper bound. Otherwise, the reference value is at most $V$. The six-point case is described in [Section 313](proof.md#s313), and the seven- and eight-point cases can be further increased to six points. The sorting value and its difference are greater than $1/1800$. Each modification item can be represented by (AH25), and the possible excess within a group is at most

$$
n\eta_r(0.658-5/9)\le(8/1500)(0.658-5/9)<1/1800.
 \tag{AH26}
$$

Therefore, the entire group is strictly less than the sorting value.

<a name="s342-05"></a>

### The bipartite comparison and equality

For each actual matrix element, first apply Cauchy–Schwarz from [Section 312](proof.md#s312), then bound the geometric mean of the two projection values by their arithmetic mean. The two sums can now be estimated separately, even if they belong to different cases. If the total sum is equal, any occurrence of (AH24) on one side will cause the corresponding group to strictly lose. For each of the four blocks $r$ with an earlier spectral drop, there exists a set of $n=8$ arrangements. Thus, these $r$ must be in the (AH23) situation on both sides. Consequently, all terms regain their individual upper bounds, and equalities hold. The proof of flat endpoints, necessity of the same block, and simultaneous standardization in [Section 326](proof.md#s326) only rely on the interval $j\le q$, individual equalities, and the corresponding flat spectrum conclusion, which now apply fully. This yields the full equality form of Theorem 36.3.

<a name="s319"></a>

## 319. Inclusion and exclusion and projection equality

<a name="s319-00"></a>

Let $Q=I_D-X$, $z=\operatorname{tr}Q=q+rt$, and

$$
\mathcal E_Q=D^{-1}\sum_i(\operatorname{tr}(QW_i))^4
 \le z^2\operatorname{tr}(Q^2)\le z^3 .
$$

Step 1 relies on $|\operatorname{tr}(QW_i)|\le z$ and Pauli orthogonality. The seven $X$ are written as $I_D-Q$ and then combined via inclusion-exclusion. Their conjugates are taken according to the original rules at specified positions. Let $b(S)$ be the value where $Q^{[v]}$ is placed exactly at $S$, and all others be unit matrices. It is non-negative. For size $j\le3$, $b(S)=D^{4-j}z^j$. Among the four points, 28 groups are affine independent, with values $z^4$. The values of the remaining 7 planes are $D\mathcal E_Q$. All five points have values $z\mathcal E_Q$, totaling 21 groups. Here, the plane calculation used in [Section 313](proof.md#s313) is employed, which is also applicable to the semidefinite contraction.

Each six-point value is at most $z^4$. Let $S_7$ be all seven retained points. Choose any two distinct points from them $i,j$.

$$
b(S_7\setminus\{i\})+b(S_7\setminus\{j\})-b(S_7)
 \le b(S_7\setminus\{i,j\}).
$$

The difference is precisely the non-negative value of $I_D-Q$ or its conjugate placed in those two positions. Therefore, seven six-point positive terms minus seven-point terms result in at most $5z^4+z\mathcal E_Q$. Within the applicable range $7D-20z>0$, thus

$$
\begin{aligned}
 \mathcal W_D(X)
 &\le D^4-7D^3z+21D^2z^2-35Dz^3+33z^4+(7D-20z)\mathcal E_Q\\
 &\le D^4-7D^3z+21D^2z^2-28Dz^3+13z^4 . \tag{AF18}
\end{aligned}
$$

When $t=0$ and $Q$ are the projections of the last $q$ coordinates, these bounds become equal. Since this block is an affine subspace, any selected point of the cube that lies in the block also automatically contains all other points. The count on the plane is $q^3$.

Divide the last row of (AF18) by $r^4$, and the resulting polynomial is $G_w(w+t)$, where

$$
G_w(y)=(1+w)^4-7(1+w)^3y+21(1+w)^2y^2-28(1+w)y^3+13y^4 .
$$

Expanded directly as $G_w(w)=W_*$. Appendix AF1 verifies $0\le w\le1/3$ and $0<t\le1/25$ using $G_w(w)-G_w(w+t)>(9/5)t$. On the other hand, divide the two errors of (AF17) by $t$, and using $1/\sqrt s\le6/5$ and $\sqrt t\le1/5$, their sum is at most

$$
\frac65\left(\frac{21}{25}+\frac{105}{625}+\frac{129}{3125}\right)
      +\frac1{625}\left(7+\frac{29}{5}\right)^2 <\frac95.
$$

This proves $W\le W_*$, and $t>0$ is strict.

<a name="s319-01"></a>

### Characterizing equality

[Section 316](proof.md#s316) and Section 317 and the above rigor show that any equality in $E,V,W$ requires $g=1,t=0$. At this point, $P$ is fully supported within the main block, and $Q$ is a projection of rank $q$. If $W$ is equal, then $\mathcal E_Q=q^3$ follows from the positive coefficients in (AF18). If $V$ is equal, then from (AF14) at $C=1,\ell=1-w$ and $V_*=(2-w)E_*-(1-w)$, it must be that $E=E_*$. And when $E$ is equal, the calculation in the $D$ dimension is

$$
r^3E=D^{-1}(r^4-q^4)+\mathcal E_Q ,
$$

Therefore, there is also $\mathcal E_Q=q^3$. This is equivalent to the fact that the absolute value of each non-zero Pauli trace is $q$. There are $D/q$ such elements according to Parseval’s theorem. The corresponding Pauli matrices are all scalars on the image of $Q$, and they must commute with each other. Ignoring the phase, they form a group. The dimension of the joint eigenspace with the specified signs is exactly $q$, so it is the image of $Q$. Undoing the Clifford change of basis for the ordered projections gives simultaneous equality. Combined with the known result in $Y$, Theorem 34.2 is proved.

<a name="s324"></a>

## 324. A density matrix at one position

<a name="s324-00"></a>

Let $\Omega=\mathbb F_2^3$ be the unilateral dimension $d=2^n$. Use the unnormalized tensor from [Section 312](proof.md#s312).

$$
|\mathcal A_d\rangle=\sum_{f:\Omega\to\mathbb F_2^n\ {\rm affine}}\bigotimes_{v\in\Omega}|f(v)\rangle,\qquad
 \mathcal B_d(L)=\langle\mathcal A_d|\bigotimes_v L_v|\mathcal A_d\rangle .
$$

Two parallel planes are defined, with the input matrix being conjugate term by term on one plane while remaining unchanged on the other, denoted as $L^{[v]}$. After translation and linear substitution, these two planes can change accordingly. When each position is positive semidefinite, $\mathcal B_d$ is non-negative and monotone in each argument. The four affine invariant points form the information set. When the remaining positions take the identity matrix, their values are the product of these four traces. [Section 312](proof.md#s312) presents these properties and the derivation for term-by-term comparison with any complex-coefficient matrix.

Let $P$ be a projection of rank $r=D-q$, $q,D$ be a power of two, $D/q\ge8$, $d\ge D$. Set $s=r/D$, $w=q/r\le1/7$. Take any density matrix $\rho$, without requiring its support to be contained in $P$. At vertex 0, place $\rho^{[0]}$. At each point in $M\subseteq\Omega\setminus\{0\}$, place $P^{[v]}$. At the remaining positions, place $I_d$. The obtained value is denoted as $\mathcal B_d(\rho;P,M)$. Let $k=|M|$ represent the number of positions.

- When $k=3$, the XOR of the three points must be zero, that is, they must be coplanar with 0. Define $Z_3=\mathcal B_d(\rho;P,M)/(d r^2)$. The $d$ in the denominator comes from a point free on another plane.

- When $k=5,6,7$, the position is arbitrary, and $Z_k=\mathcal B_d(\rho;P,M)/r^3$ is defined. When comparing different positions, $Z_k$ still depends on $M$.

<a name="s324-01"></a>

### Theorem 35.2

Within the above range and under each sub-faceted,

$$
\begin{aligned}
 Z_3&\le m_3=1-w+w^2,& Z_5&\le m_5=1-2w+3w^2-w^3,\\
 Z_6&\le m_6=1-3w+6w^2-3w^3,&
 Z_7&\le m_7=1-4w+10w^2-6w^3 .
\end{aligned} \tag{AG3}
$$

$P$ Take the projection of the first $r$ coordinates; $\rho$ take any computational basis pure state, and all four equations are equal. Thus, (AG3) also determines the maximum possible eigenvalue of the corresponding single-point contraction operator. The scalar bound in [Section 313](proof.md#s313) only requires $\rho=P/r$. Here, any direction can be chosen at one position.

<a name="s324-02"></a>

### Sorting constant

In the computational basis, the first $r$ labels form a subspace of size $D$, excluding the last affine block of size $q$. After dividing by $\log_2 q$, the remaining point is removed. The affine group at this point is transitive on other points. By adding low-level translations, any retained label can be transferred to another retained label. Therefore, fixing vertex 0 such that the count of a certain retained label equals the average count at that position is $P/r$. The four constants are respectively $E_*,V_*,W_*,Y_*$ of (AF5). [Section 331](proof.md#s331) also calculates them directly. If $P$ is known to lie within a stabilizer code of rank $D$, then the proof in [Section 331](proof.md#s331) also holds for $D/q=4$.

<a name="s314"></a>

## 314. Joint measurement of large Pauli expectations

<a name="s314-00"></a>

Let $H$ be the subgroup generated by the labels of all $a_i>1/2$. For two anticommuting Paulis the squared expectations in any state sum to at most 1, as follows by squaring a real linear combination. Thus $H$ is commuting. Choose Clifford coordinates identifying it with all $Z$ characters on the ancillary qubits and abbreviate

$$
h=d/D,\qquad g=|H|/h,\qquad B=(r/d)|H|=sg .
$$

$g$ is an integer power of 2, allowing negative exponents. The dimension of each combined eigenblock is $d/|H|=r/B$. Let $p_i$ be the probability of measuring the auxiliary label $i$ under $P/r$. Translate the largest entry to the origin and write

$$
x=p_0=\max p_i=1-t,\qquad x\le1/B,\quad
 C=\sum_i p_i^2,\quad J=\sum_i(p*p)_i^2 ,
$$

Where $*$ represents the XOR convolution. According to the Parseval equation for auxiliary characters,

$$
\pi(H)=BC,\qquad \frac rd\sum_{i\in H}a_i^2=BJ . \tag{AF8}
$$

Write $\eta=147/1000,\ \rho=\min(\eta,t)$. Any non-zero auxiliary difference is separated by a generating character, and its low-probability side mass is less than $(1-1/\sqrt2)/2<\eta$. For $i\ne0$, if 0 is on the low side, use $p_i\le p_0$. Otherwise, $i$ itself is on the low side, hence $p_i\le\rho$. For a non-zero difference $z$, the convolution $(p*p)_z$ pairs up on both sides of the delimiter. The mass on the smaller side is at most $\eta$, and the mass on the other end of each pair is at most $x$. When $t<\eta$, the smaller side contains no 0, and the mass is again at most $t$. Therefore

$$
x^2\le C\le\min(x,x^2+\rho t),\qquad
 J\le\min\left(C,\ C^2+2\rho x(1-C),\ \frac{1+(1-2t)^4}{2}\right). \tag{AF9}
$$

The first term comes from points in the convolution not exceeding $C$. The second term uses $(p*p)_0=C$ and the above non-zero difference estimate. The last term writes $J$ as the average of the fourth power of characters. After fixing $p_0$, the residual is incorporated into a single non-zero label due to convexity. If there are no non-zero labels, then $t=0$.

Let $\mathcal C=H^\perp$ denote the symplectic complement, consisting of Paulis that preserve the ancillary label. If $\gamma\notin\mathcal C$, the operator anticommutes with a generator having large expectation, so $a_\gamma\le1/2$. Alternatively use the trace distance between $P/r$ and $W_\gamma PW_\gamma/r$. The difference of the projections has rank at most $2r$, giving the upper bound $\sqrt{1-u_\gamma}$. Measuring the generator of anticommutation yields a lower bound greater than $1/\sqrt2$, hence $u_\gamma\le1/2$. If $x\ge1/2$, for any flipped auxiliary bit, the $Z$ expectation is at least $1-2t$. Using the same trace distance and the square sum bound for anticommutation, we obtain $u_\gamma,a_\gamma\le4tx$. Thus, set

$$
f=\begin{cases}\min(1/2,4tx)&x\ge1/2,\\1/2&x<1/2.\end{cases}
$$

In $\mathcal C\setminus H$, each block contains trace-free logical Pauli multiplication symbols. The main block takes the difference between the projection compression and the unit matrix of that block, while other blocks directly use its trace, hence $|c_\gamma|\le1/B-x+t$. Combining with the definition of $H$ yields

$$
A=\min\{1/2,\max(f,(1/B-x+t)^2)\},\qquad E\le BJ+A(1-BC). \tag{AF10}
$$

<a name="s327"></a>

## 327. Two Fourier representations of a one-point contraction

<a name="s327-00"></a>

The following proves Theorem 35.2. Take the Pauli labeling group $\Gamma=\mathbb F_2^{2n}$, and denote $\chi_\gamma(i)$ as the commutation sign. Let

$$
c_i=\operatorname{tr}(PW_i)/r,\quad a_i=c_i^2,\quad b_i=\operatorname{tr}(\rho W_i),
 \quad \pi_i=(r/d)a_i,\qquad E=\frac rd\sum_i a_i^2.
$$

These expectations are real numbers, $\sum_i\pi_i=1$. The plane intersects every conjugate plane at an even number of points. Therefore, the plane formula in [Section 313](proof.md#s313) gives

$$
G:=Z_3=\frac rd\sum_i c_i^3 b_i\le\sqrt E . \tag{AG5}
$$

The final formula is obtained from $|b_i|\le1$ and the Cauchy–Schwarz inequality with $\pi$ as the coefficient.

Let $k=5$ be paired along the difference between two empty points. If the two points are on different surfaces, use $P^\sharp=P$. Otherwise, use $P^\sharp=\bar P$. Define

$$
u_\gamma=\operatorname{tr}(P W_\gamma P^\sharp W_\gamma)/r,\qquad
 v_\gamma=\operatorname{tr}(\rho W_\gamma P^\sharp W_\gamma),\qquad
 \langle h\rangle=\frac1{dr}\sum_{\gamma\in\Gamma}h_\gamma .
$$

The brackets here do not always represent a mean value of 1. Both functions are at $[0,1]$, and $\langle u\rangle=\langle v\rangle=1$. According to (AF6), the empty pairs force the two Pauli labels to be the same, and the remaining two pairs contribute $ru_\gamma$. The pair involving the density matrix contributes $v_\gamma$. Therefore

$$
Z_5=\langle u^2v\rangle,\qquad
 \langle u^2\rangle=E,\qquad \langle uv\rangle=G,\qquad Z_5\le E. \tag{AG6}
$$

Indeed, $\epsilon_i$ defines $W_i^{\mathsf T}=\epsilon_i W_i$, which in both pairings yields $\delta_i=1$ or $\delta_i=\epsilon_i$. Then $u$ is the symplectic Fourier transform of $\delta_i\pi_i$, and $v$ is the transform of $\delta_i(r/d)c_i b_i$. The symbols in the quadratic sum cancel out pairwise. The cubic sum itself can vary with the pairing, and each upper bound below applies to both cases. By multiplying by several factors to form an identity matrix, $Z_7\le Z_6\le Z_5$ is obtained. The positions are selected according to the inclusion relationship.

<a name="s327-01"></a>

### Joint Measurement

Take the commuting group $H$ generated by all $a_i>1/2$ labels, which is Clifford-normalized into the $Z$ character group on auxiliary positions. Exchangeability and normalization are described in [Section 314](proof.md#s314). This transformation preserves the entire cube expression, since the Clifford operators on both faces are conjugate, and $d^{-1}\sum W_i^{\otimes4}$ remains invariant under the fourfold conjugation of Clifford. [Section 329](proof.md#s329) will also expand $H$ once before standardization, and the standard coordinates will be reselected after the expansion. Let it be

$$
g=|H|D/d,\qquad B=(r/d)|H|=sg,\qquad
 x=p_0=\max_i p_i=1-t,\qquad C=\sum_i p_i^2,\qquad J=\sum_i(p*p)_i^2 ,
$$

Here, $p$ is the auxiliary label distribution obtained from measuring $P/r$, and $*$ represents the XOR convolution. The maximum probability labels have been shifted to 0. The dimension of each joint eigenblock is $r/B$, hence $Bx\le1$. $\mathcal C=H^\perp$ denotes the Pauli matrix without flipping the auxiliary labels. Let $\xi$ be the label distribution obtained from measuring $\rho$. Due to the real characters on $H$ and orthogonality.

$$
\pi(H)=BC,\quad \frac rd\sum_{i\in H}a_i^2=BJ,\quad
 \langle 1_{\mathcal C}\rangle=1/B,\quad
 \langle 1_{\mathcal C}u\rangle=C,\quad
 V_c:=\langle 1_{\mathcal C}v\rangle=\sum_i p_i\xi_i\le x . \tag{AG7}
$$

As in [Section 314](proof.md#s314), let $\eta=147/1000$ and $R_0=\min(t,\eta)$. The probability of non-zero labels does not exceed $R_0$, and the convolution of non-zero differences does not exceed $2xR_0$. This is because one of the generated characters separates the two ends of the difference, and the small side mass is less than $\eta$. Hence

$$
x^2\le C\le\min(x,x^2+tR_0),\qquad
 J\le\min\{(1+(1-2t)^4)/2,\ C^2+2\eta x(1-C)\}. \tag{AG8}
$$

$\mathcal C$ There is also $a_\gamma,u_\gamma\le f$, where $x\ge1/2$ gives $f=\min(1/2,4tx)$, otherwise $f=1/2$. For $a$, use the anticommutation square sum bound. For $u$, compare the trace distance between $P/r$ and $W_\gamma P^\sharp W_\gamma/r$. It is at most $\sqrt{1-u_\gamma}$, while a flipped generated character provides an upper bound greater than $1/\sqrt2$, and the probability of the main label also yields an upper bound of $1-2t$. Here, $H$ has been standardized, and the itemwise conjugation does not change the auxiliary measurement probabilities.

<a name="s327-02"></a>

### Improvement of representation mass

Write $E_c=\langle 1_{\mathcal C}u^2\rangle$. By applying the restriction of the Fourier transform and the triangle inequality, $E_c\le B^{-1}\sum_{\gamma\bmod H}\pi(\gamma+H)^2$. Except for the principal conjugates, the mass of non-flipped conjugates is at most $B M_0$, and the mass of flipped conjugates is at most $B M_1$, where

$$
M_0=(1/B-x)^2+tR_0,\qquad M_1=2xR_0,\qquad M=\max(M_0,M_1).
$$

This is the block calculation of [Section 315](proof.md#s315). When $B\le1$, it can also be done using $\pi(\mathcal C)\ge C$. In fact, if $P_{ij}$ is based on the blocks of auxiliary labels, then

$$
\pi(\mathcal C)=r^{-1}\sum_i\operatorname{tr}(P_{ii}^2)
 \ \ge\ r^{-2}\sum_i\operatorname{tr}(P_{ii})^2=C .
$$

The rank of each compression block is at most $r$, which is the basis of the above formula. Therefore, at least $(1-B)C$ of the masses beyond the principal cocharges can be estimated using $M_0$.

$$
E_c\le U:=BC^2+M(1-C)+M_0(1-B)C . \tag{AG9}
$$

All polynomial bounds using $M$ can be substituted into $M_0,M_1$ respectively.

<a name="s348"></a>

## 348. At most one exceptional coset in the centralizer

<a name="s348-00"></a>

Write $E_c=\langle1_{\mathcal C}u^2\rangle$, $V_c=\langle1_{\mathcal C}v\rangle$. By (AG7),

$$
\langle1_{\mathcal C}\rangle=1/B,\qquad
 \langle1_{\mathcal C}u\rangle=C,\qquad V_c\le x.
$$

Note that $V_c$ is the sum of $v$ over a specified set, and $V$ is the third moment. For any $\lambda\ge0$, it can be obtained using (AF13), (AG11), and (AG12).

$$
\begin{aligned}
 V&\le (1+2\lambda-f)E_c^{\rm ord}
             +f E-(2\lambda+\lambda^2)C+\lambda^2/B,\\
 Z_5&\le E_c-\ell^2(1/B-V_c)+f^2(1-V_c)
                 &&(B=s,\ \ell=2/3-4t\ge0),\\
 Z_5&\le a+\frac{E_c-2aC+a^2/B}{1-a}
                 &&(a=f^2<1).
 \end{aligned}
 \tag{AI8}
$$

The first line $E_c^{\rm ord}$ specifically refers to $P^\sharp=P$. The remaining two lines apply to both $P^\sharp$. In the centralized case of the first line, it is denoted by $(1-u)(u-\lambda)^2\ge0$, while in the outer case, it is denoted by $u^3\le f u^2$. The second line is denoted by $u\ge\ell$ in the centralized case. The third line uses $(u^2-a)_+\le(u-a)^2/(1-a)$ in that case. The following estimates also control both versions of $E_c$.

There exists upper bounds $\sum_{i\ne0}p_i^2\le L_0$, $\max_{z\ne0}(p*p)_z\le N_0$. By the block and Fourier formulas in (AF11)–(AF12),

$$
E_c\le\frac1B\sum_{\xi\in\Gamma/H}\pi(\xi)^2,\qquad
 \pi(\xi)=B\sum_i|\operatorname{tr}(P_{i,i+z}U)/r|^2 .
 \tag{AI9}
$$

Here, $\pi(\xi)$ represents the mass of the entire coset, $\Gamma$ is the full Pauli label group, $z$ is the auxiliary flip, and $U$ is the remaining logical Pauli. The second type of pairing Fourier transform uses a transpose symbol, and the absolute value is taken for each coset. The mass of the principal coset is $BC$. The mass of flipped cosets is at most $B N_0$, and the mass of other non-primary cosets is at most $B M_0$, where $M_0=(1/B-x)^2+L_0$.

<a name="s348-01"></a>

### Improvement

Let $B=s$, define

$$
d_0=1/s-x,\qquad
 b=\max\{d_0^2/2+L_0,\ 1/9+L_0,\ N_0\}.
$$

Among the nonprincipal cosets that do not flip ancillary qubits, at most one mass exceeds $s b$. Indeed the principal block $X=P_{00}$ is a positive contraction in dimension $D$ and $Q=I_D-X$ has trace $rd_0$. For each nonidentity logical Pauli $U$ set $a_U=|\operatorname{tr}(XU)|/r=|\operatorname{tr}(QU)|/r$. If $U,W$ anticommute, then $a_U^2+a_W^2\le d_0^2$. For distinct commuting nonidentity labels, choose signs to obtain

$$
a_U+a_W=\operatorname{tr}(Q(\pm U\pm W))/r\le (D/2)/r=2/3 .
$$

This is because the positive part of [H] has only an eigenvalue 2, with multiplicity $D/4$. Therefore, at most one $a_U^2$ can exceed $\max(d_0^2/2,1/9)$. The contributions of the remaining auxiliary blocks to each square sum are at most $L_0$. The claim is established.

Starting from (AI9), first estimate the non-primary spinors using $s b$, and then add the difference for any possible unique exceptions.

$$
E_c\le s C^2+b(1-sC)+s M_0(M_0-b)_+ .
 \tag{AI10}
$$

If $M_0\le b$, then no correction is required. This improvement also applies to the measurements after doubling the commuting group as described in [Section 353](proof.md#s353).

<a name="s350"></a>

## 350. Six-point moments in small commuting groups

<a name="s350-00"></a>

Now consider $g\le1/2$. Let $h'=d/(2D)$ be a positive integer. The sequence $a_i=c_i^2$ satisfies $0\le a_i\le1,\ \sum_i a_i=8h'/3$. By (AF4),

$$
V=\frac{\sum_{i,j}a_i a_j a_{i+j}}{(\sum_i a_i)^2}.
 \tag{AI12}
$$

Using the binary rearrangement principle in [Section 317](proof.md#s317), after arranging in a non-increasing order, it can be transformed into any non-increasing sequence with the same total sum and all prefix sums being not too large, which provides an upper bound for $V$.

<a name="s350-01"></a>

### The upper bound is obtained from more than half of the total amount

If

$$
2\sum_i(a_i-1/2)_+\le(p/256)h',
 \tag{AI13}
$$

First, fill $(p/256)h'$ positions at height 1, and then fill up to the total amount $8h'/3$ at height $1/2$. To ensure the segment length is an integer, perform a tensor product with the constant 1 on the 256-element binary group, which also multiplies the numerator and denominator by $256^2$. [Section 317](proof.md#s317) proves that the last incomplete small block can be treated as a three-line element according to the average height. The reason is that its block number is non-zero, and the three slots do not fall into it simultaneously. When two slots are occupied, the third slot is in the zero block of the constant value. Therefore, only a column of constants using $h'$ as units needs to be calculated.

When $g\le1/4$, at most $h'/2$ positions exceed $1/2$, and $p=133$ is optional. When $g=1/2$, $|H|=h'$. There is $a_i\ge d_*=(1-2t)^2$ at $H$, and the average of these $a_i$ is $C\le(1+d_*)/2$. If $d_*\ge1/2$, (AI13) divided by $h'$ at most $2C-1\le d_*$. If $d_*<1/2$, and $2(a_i-1/2)_+\le(a_i-d_*)/(1-d_*)$ is used on $[d_*,1]$, the resulting average is at most $1/2$. Since $H$ is no greater than $1/2$, only $p/256\ge\max(d_*,1/2)$ is required.

| $t$ Lower endpoint | .04 | .06 | .08 | .10 | .12 | .14 |
| --- | --- | --- | --- | --- | --- | --- |
| $p$ | 217 | 199 | 181 | 164 | 148 | 133 |
| $V$ Strict upper bound | .536 | .519 | .503 | .488 | .476 | .464 |

Each column can be used until $t=1/2$. This provides the $V$ control for lines 6–11 of [Section 347](proof.md#s347).

<a name="s350-02"></a>

### The upper bound is obtained from the number of larger cosets

Let $g=1/2$ be those outside the principal conjugacy classes, $|c_i|\le c_+$ be those in non-principal conjugacy classes, and at most $|c_i|>b_+$ exist in two such classes. Taking $h'$ as the unit, three blocks of equal height $1,A,A$ are filled sequentially: $A=\min(1/2,c_+^2)$. The remaining part is filled up to the required total height $b_+^2$. The following rows follow the same pattern: $b_+^2\le A$. The prefixes and controls are directly obtained from the upper limit of height and the total amount. The last incomplete block can also be filled using the average height. AI2 Precise Calculation (AI12), obtained

| [Section 347](proof.md#s347) Line Number | $c_+$ | $b_+$ | $V$ Strict upper bound |
| --- | --- | --- | --- |
| 1 | .67 | .625 | .502 |
| 2 | .68 | .625 | .508 |
| 3 | .708 | .625 | .532 |
| 4 | .67 | .67 | .516 |
| 5 | .68 | .68 | .528 |

The last two lines do not require additional number bounds. The geometric facts required for the first three lines are proved in the next section.

<a name="s351"></a>

## 351. Commutation between three classes of large Paulis

<a name="s351-00"></a>

In this section, let $g=1/2$, then $B=3/8$, and the dimension of the main block is $2D$. The Pauli matrices for the ancillary qubits are transformed into logical Pauli operators multiplied by a sign within the main block. Two different non-prime subspaces yield different non-identity logical labels. Here, a favorable sign is chosen such that the expected value of the representation is non-negative.

<a name="s351-01"></a>

### Two and three commuting representatives

Two non-inverting exchange representations from different non-primary subspaces have a dimension $D/2$ for the common origin space within the principal subspace. Their joint positive probability in $P/r$ is at most

$$
u_0=D/(2r)+t=2/3+t .
$$

Let its expectation be $a_1,a_2$, and the union bound be $a_1+a_2\le2u_0$. For three representatives that are not flipped and exchange pairwise, coming from different non-prime subspheres, there is

$$
a_1+a_2+a_3\le5/3+4t .
 \tag{AI14}
$$

If the three logical labels are linearly independent, the probability that all three are positive simultaneously is at most $1/3+t$. The union bound yields a stronger value of $5/3+2t$. If they are correlated, the product of the three in the main block is $\pm I$. When all are positive, their sum equals 3 only in the joint positive space, and otherwise it is $-1$. The joint positive probability within the main block is at most $2/3$. Outside the block, an estimate of 3 is obtained, giving $4(2/3)-(1-t)+3t=5/3+4t$. When a negative sign is used, the sum within the main block is at most 1.

<a name="s351-02"></a>

### The enhancement of $t\le0.04$

The elements of $|c_i|>5/8$ involve at most two non-primary cosets. Such representations do not flip ancillary qubits, as $4t(1-t)<(5/8)^2$. Conversely, there exists a representation coming from three different non-primary cosets, denoted as $b=5/8$.

- If there are no anticommutation pairs, (AI14) contradicts $3b>5/3+4t$. If the three representatives anticommute pairwise, the sum of their squared expectations is at most 1, which contradicts $3b^2>1$.

- If there is exactly one pair of anticommutations, denoted as $A,B'$, and the third is $C'$, then $S=(A+B')/\sqrt2$ is an inverse swap with $C'$. In the principal block, $S,C',SC'$ has no traces, so the dimension of the combined positive space remains $D/2$. Since the sum of the expectations of the two is greater than $(1+\sqrt2)b$ and at most equals $2u_0$, this leads to a contradiction.

- If there are two pairs of antisymmetric operations, denoted as $A$ and $J,K$, both are antisymmetric, while $J,K$ is symmetric. Let $S=(J+K)/2,\ T=S^2=(I+JK)/2$ and $p=\operatorname{tr}(PT)/r$ be defined. On $T$, $S$ and $AT$ are two antisymmetric involutions, and $T$ and $A$ are symmetric. $S$'s expectation is greater than $b$, and $AT$'s expectation is at least $b+p-1$. The rank of $T$ within the main block is $D$, since $JK$ is not a scalar. Any real unit direction combination $\cos\theta\,S+\sin\theta\,AT$ has $D/2$ dimensions in both positive and negative eigenspaces within the main block, as it is anti-commutative with orthogonal directions. Its expectation is at most $\min(p,2u_0-p)$. Maximizing over directions gives

$$
b^2<\min(p,2u_0-p)^2-(b+p-1)_+^2
 \le u_0^2-(b+u_0-1)^2 .
 \tag{AI15}
$$

The maximum value of the intermediate method occurs at $p=u_0$, which can be verified using monotonicity on both sides. The last equation increases with $u_0$, but is also strictly less than $b^2$ at $u_0=2/3+0.04$. This is a contradiction.

This proves the number bound required in [Section 350](proof.md#s350). In the last case, the two pairwise estimates from [Section 330](proof.md#s330) are used, and here all four exchange relations need to be excluded simultaneously.

<a name="s352"></a>

## 352. Plane terms in small groups

<a name="s352-01"></a>

### Line 11

When $g\le1/4$, then $B\le3/16$. $H$ is surrounded by $|c_i|\le1/\sqrt2$, and $\pi(H)\le B$. Hence

$$
G\le 1/\sqrt2+(1-1/\sqrt2)B<0.7665 .
$$

When $g=1/2,\ 0.14\le t\le1/2$, use $y^3\le(11/20)y^4+(5/11)y^2$ in $H$, and $1/\sqrt2<0.70711$ for the external part, resulting in

$$
G\le B\big[(11/20)J+(5/11)C\big]+0.70711(1-BC).
 \tag{AI16}
$$

Due to the upper bound $J$ from (AI7), taking the two ends of $C$ at $[.14,.147]$ and $[.147,.5]$, the far group verification of AI1 yields an upper bound less than $0.7665$.

<a name="s352-02"></a>

### Convexity when the trailing mass is fixed

Set $g=1/2,\ t\le0.14$ below. For simplicity, it is placed here.

$$
C_*=x^2+t^2,\qquad J_j=\tfrac12[1+(1-2t)^j]\ (j=3,4),\qquad
 H_0(a)=B J_3+a(1-BC_*) .
$$

The absolute expectations in $H$ all lie in $[1-2t,1]$. For $0\le a\le1$ both $y^3-ay^2$ and $y^4-ay^2$ are convex on this interval. Concentrate the entire mass outside $p_0$ on a single label and average over the resulting choices with the label weights. Thus

$$
B\mathbb E_H(|c_i|^j-a c_i^2)\le B(J_j-a C_*),\qquad j=3,4 .
 \tag{AI17}
$$

If $H$ contains only identity labels, $t=0$ holds directly. In particular, when $|c_i|\le c_+$ holds for all $i\notin H$,

$$
E\le E_*(c_+):=B J_4+c_+^2(1-BC_*) .
 \tag{AI18}
$$

<a name="s352-03"></a>

### Rows 1–8

Select $a\ge1/2$ and $a^2>4tx$ from the following table. Outside $H$, only the positive excess of $c_i b_i>a$ should be considered. All these labels remain unchanged and commute pairwise, because the sum of the products of expectations for a pair of anticommuting labels across two states is at most 1. For each non-primary subspace with positive excess, take a representative with the largest product, and arrange them in non-decreasing order according to this product $y_j$. $Q_0$ is the unified upper bound for $H$ outside $c_i^2$, and the mass of each nonprincipal hyperplane $\pi$ is at most $B Q_0$.

If at most two cosets have a positive excess, then by the bound on the two expectations in [Section 351](proof.md#s351) or $2/\sqrt2<1.416$

$$
G\le H_0(a)+B Q_0(U-2a).
 \tag{AI19}
$$

Here, $U$ is taken as $4/3+2t$ or $1.416$, and there is also $U\ge a+1/\sqrt2$. Therefore, it is valid when there is either one or no excess.

If at least three cosets have a positive excess, let $H_3=5/9+4t/3$. From (AI14), there is $y_1+y_2+y_3\le3H_3$. Using $y_3$ as a reference, at most the first two cosets contribute a positive excess, giving

$$
G\le B\mathbb E_H|c_i|^3 + y_3(1-BC)+3B Q_0(H_3-y_3)
 \le H_0(H_3).
 \tag{AI20}
$$

Indeed, $1-BC-3B Q_0\ge1-3/8-9/16>0$, thus $y_3$ can be elevated to $H_3$, and then using (AI17).

| Row number | $t$ Interval | $a$ | $Q_0$ | $U$ | $G$ Upper bound |
| --- | --- | --- | --- | --- | --- |
| 1 | $[0,.04]$ | .5 | $.67^2$ | $4/3+2t$ | .744 |
| 2–3 | $[0,.04]$ | .5 | $.5$ | $4/3+2t$ | .751 |
| 4–6 | $[.04,.06]$ | .5 | $.5$ | 1.416 | .740 |
| 7 | $[.06,.08]$ | .55 | $.5$ | 1.416 | .750 |
| 8 | $[.08,.10]$ | .601 | $.5$ | 1.416 | .761 |

AI1 verifies each line $a^2>4tx,\ H_3>a$ and two upper bounds. Lines 9 and 10 will directly derive the upper bound of $G$ from $Z_5$.

<a name="s353"></a>

## 353. Five-point terms after enlarging the group

<a name="s353-00"></a>

Now only $Z_5$ on lines 2–10 remains. In each row of the table below, compare the corresponding interval in [Section 347](proof.md#s347) with $c$ and $c_0$. Both methods are acceptable when equality is reached. $T$ is the upper limit of the original $t$.

| Row number | $c_0$ | $T$ | $c\le c_0$ methods and upper bounds | $c\ge c_0$’s upper bound |
| --- | --- | --- | --- | --- |
| 2 | .670 | .08 | Just the right branch | .595 |
| 3 | .680 | .06 | Just the right branch | .587 |
| 4 | .670 | .06 | Tangent,.600 | Only connected at the equal sign |
| 5 | .670 | .08 | Just the right branch | .595 |
| 6 | .680 | .06 | Just the right branch | .587 |
| 7 | .670 | .08 | Tangent,.595 | .595 |
| 8 | .675 | .10 | The fourth moment,.591 | .591 |
| 9 | .684 | .12 | The fourth moment,.589 | .589 |
| 10 | .695 | .14 | The fourth moment,.5905 | .5905 |

The $T$ formulas in the first few lines are expanded over a common rectangle. The smaller $c$. Lines 8–10 use $Z_5\le E_*(c_0)$. Lines 4 and 7 use (AG13), that is

$$
Z_5\le E_*(c_0)-2\lambda x^2+\lambda^2/B+(2\lambda-\lambda^2)G .
 \tag{AI21}
$$

Indeed, subtract $u^2(1-v)$ from $E$ on the decentralized sub, using $u^2\ge2\lambda u-\lambda^2$. Due to $\langle1_{\mathcal C}uv\rangle\le\min(G,V_c)$, the above formula is obtained at $0\le\lambda\le2$. In row 4, take $\lambda=0.085,\ G\le0.740$. In row 7, take $\lambda=0.065,\ G\le0.750$. The tangent and energy groups of AI1 verify these boundaries.

<a name="s353-01"></a>

### The larger $c$

Each right branch satisfies $c_0^2>4T(1-T)$. Therefore, a signed Pauli operator attaining $c$ must commute with the original $H$. Adding it to the group doubles its size, yielding the new $B'=s$. When standardizing with Clifford, the original measurement bits are retained as the first few positions, while the new characters serve as the last position. The smaller side mass of the new character is $R'=(1-c)/2$. Let $\tau$ represent the probability that it occurs outside the original principal block and on the larger side of the new character. Then $0\le\tau\le t\le T$, the probability of a new main tag.

$$
X=1-R'-\tau=(1+c)/2-\tau>1/2 .
$$

It turns out that the small side masses of the generated characters are all less than $(1-1/\sqrt2)/2\le R'$. Therefore, there is $u_i\le f'=1-c^2$ outside the new centered molecule, which can be demonstrated by the trace distance argument in [Section 314](proof.md#s314). The maximum value of the convolution with non-zero differences is $2XR'$. The probabilities beyond the main label consist of the entire small side of the new character and the remaining part of the large side of the new character, with masses of $R',\tau$ respectively. Hence, it can be taken as

$$
L'_0=(R')^2+\tau^2,\qquad N'_0=2XR',\qquad
 X^2\le C'\le X^2+L'_0 .
 \tag{AI22}
$$

This square sum estimate preserves the relative position of the two measurements.

Substitute (AI10) and (AI8) in the third row using $x=X,\ a=(1-c^2)^2$. Just check $(\tau,c)\in[0,T]\times[c_0,0.708]$. Substitute each of the six branches for (AI10) and take the values at both ends of $C'$. Verify the five ext groups of AI1 on the right side of the table. The value of 0.708 is used only for polynomial verification. The actual generating elements selected satisfy $c\le1/\sqrt2$.

Up to this point, all rows in [Section 347](proof.md#s347) have been proved. $g$ is an integer power of 2, so [Sections 349](proof.md#s349) and 350–353 cover all cases. Lemma 37.2 is proved, and Theorem 37.1 follows in [Section 346](proof.md#s346).

<a name="s331"></a>

## 331. Seven-point planes in the principal block

<a name="s331-00"></a>

Let $g=1,\ t\le0.08$ be used below. The dimension of the main block is $D$. Set $X=P_{00}$, $Q=I_D-X$, and $z=\operatorname{tr}Q/D=(w+t)/(1+w)$. First, fix vertex 0 in $D$ dimension as an arbitrary density matrix $\sigma$. Place $X$ on $M$, and take the conjugate according to [Section 324](proof.md#s324). Let $y=w+t$. Define

$$
\begin{aligned}
 p_3(y)&=(1+w)^2-3(1+w)y+3y^2,\\
 p_k(y)&=(1+w)^3-k(1+w)^2y+\binom k2(1+w)y^2-h_k y^3,\\
 &(h_5,h_6,h_7)=(7,13,21).
\end{aligned} \tag{AG17}
$$

In this section, it is proved that after normalization according to $r$ in [Section 324](proof.md#s324), the value is at most $p_k(y)$. In the sorting case of $t=0$, $p_k(w)=m_k$ and equality are achievable. Here, $r$ is still used for normalization, allowing $\operatorname{tr}X<r$.

The $I_D$ at each position is divided into two positive operators $Q$ and $X$. The selection of $Q$ is called a hit. Taking the matrix according to the conjugate rule, and using the identity matrix outside $M$. The cube values of each hit set are non-negative, and their sum equals $D^3$. Dividing by $D^3$ yields a probability distribution. Due to the properties of the information set, the probability of a point being hit is $z$, and the probability of a pair being hit simultaneously is $z^2$. If $k=3$, the non-positive terms at the end in the inclusion-exclusion method can be directly omitted, resulting in $p_3$.

For $k\ge5$, the seven non-zero vectors are regarded as points on the Fano plane. When the XOR of three points is zero, it is called a line. Otherwise, it is called an independent triple. An independent triple and vertex 0 form a set of information points, so the probability of simultaneous hit is $z^3$. For the line $L$, let the probability of simultaneous hit of three points be $a_L$. Take any $i\in M\setminus L$, and the probability of hitting $L$ and $i$ simultaneously is $z a_L$, as derived from the formula in [Section 313](proof.md#s313) for a point inside a plane.

For the actual hit set $S\subseteq M$, let $j=|S|$ and $l(S)$ represent the number of lines contained therein. For each independent triple in $S$, if its XOR is still in $M$, a weight of $3/4$ is assigned. Otherwise, a weight of 1 is assigned. The sum of weights is denoted as $b_M(S)$. There exists a setwise inequality.

$$
1_{j>0}\frac{(j-1)(j-2)}2
 \ \ge\ b_M(S)+l(S)\,[1-\gamma_k(j-3)],
 \qquad (\gamma_5,\gamma_6,\gamma_7)=(3/4,3/4,1/2). \tag{AG18}
$$

This finite assertion does not involve matrices. After fixing 0, the defects can be assigned to $1,2$ or 1. Thus, each $k$ requires only one $M$. AG2 verifies $32+64+128$ subsets with integers (AG18), and yields $b_M(M)=7,13,21$.

The expected value on the left side equals $1-kz+\binom{k}{2}z^2-\Pr(S=\varnothing)$. The expected value on the right side is

$$
h_k z^3+\sum_{L\subseteq M}a_L[1-\gamma_k(k-3)z],
$$

Here, the summation is performed only for lines. When $z\le1/3$, each square bracket is non-negative, thus yielding (AG17). In practice, $z\le(1/7+0.08)/(1+1/7)<1/3$. For $D/q=4,t=0$, there is also $z=1/4$. When the projection is sorted and vertex 0 is fixed as a retained label, a hit indicates an affine map on the quotient space that takes a deleted value. The hit set does not contain lines. If the XOR of three independent points within it remains $M$, then that point must also be a hit. Therefore, (AG18) is equal. When the three-point scheme is omitted, the hit probability also becomes zero. For $P$, which is supported within the $D$-dimensional stabilizer code, if the input of vertex 0 is not supported there, and the remaining designated points form corresponding planes or cubes, only the compression of the input in that code is used, and the trace of the multiplication does not exceed 1.

<a name="s333"></a>

## 333. Local strictness and the one-point operator bound

<a name="s333-00"></a>

To verify (AG19), given the target value $m_j$, let

$$
D_0=m_j-p_k(w+a^2)-A_k(a),\qquad
 D_1=m_j-C_k(a),\qquad \Delta=D_0D_1-B_k(a)^2 .
$$

If $D_0,D_1,\Delta$ is positive, then the right-hand side of (AG19) is strictly less than $m_j$. For $0\le w\le1/7$, AG1 is verified individually in the following table. The "cancellation" in the table applies only to $D_0$ and $\Delta$, while $D_1$ does not have a cancellation factor.

| $k$ | $j$ | $a$ closed interval | Cancel out |
| --- | --- | --- | --- |
| 3 | 3 | $[0,0.283]$ | $a^2$ |
| 5 | 5 | $[0,0.283]$ | $a^2$ |
| 6 | 6 | $[0,0.283]$ | $a^2$ |
| 7 | 7 | $[0,0.224]$ | $a^2$ |
| 6 | 7 | $[0.223,0.283]$ | None |

Because $0.223^2<0.05<0.224^2$ and $0.283^2>0.08$, the first four rows cover all the local intervals of the first three types $k$ and $t\le0.05$ at seven points. The remaining part at seven points can be enlarged at any position to an identity matrix, and then $Z_6<m_7$ is applied in the last row. When $t=0$ (AG19), the conclusion is directly obtained. Combining [Sections 328](proof.md#s328)–330, Theorem 35.2 is proven, and thus the proof of the main theorem given in [Sections 325](proof.md#s325)–326 is also completed.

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

<a name="s367"></a>

## 367. A sharp mixed fourth moment of Pauli coefficients

<a name="s367-01"></a>

### Abstract

Consider two positive contractions. The first has trace $p$ a power of two and the second has trace $r$ between $p$ and $2p$. We determine the maximum inner product of their squared Pauli coefficient vectors, allowing arbitrary ancillary qubits, nonintegral $r$ and noncommuting inputs. Two parallel stabilizer codes and the symmetry of the complementary operator govern equality. As an application, this method solves a class of single-register given spectral fourth moment problems with allowed adjacent truncations, and removes the amplitude constraints in the planar comparison class described in [Section 361](proof.md#s361).

Let $d$ be a power of two, and $\mathcal P_d$ be all Hermitian Pauli tensor products. Each label represents only one representative. Write

$$
\Phi(A,A,B,B)=d^{-1}\sum_{W\in\mathcal P_d}
       \operatorname{tr}(AW)^2\operatorname{tr}(BW)^2 .
$$

The stabilizer code is a specified joint eigenspace of a certain commuting Pauli group. In this paper, a label group is used for counting, and the overall phase is not considered as a new label. Different eigenspaces belonging to the same label group are called parallel codes, allowing the same eigenspace to be selected.

<a name="s367-02"></a>

### Theorem 39.1

Let $p$ be a power of two, $2p\le d$, $r\in[p,2p]$. If $0\preceq A,B\preceq I$ and $\operatorname{tr}A=p,\ \operatorname{tr}B=r$, then

$$
\Phi(A,A,B,B)\le p\big[p^2+(r-p)^2\big].
 \tag{AK1}
$$

Each parameter can be taken. Equality holds only when the following conditions are satisfied.

- There exists a pair of parallel rank $2p$ stabilizers, each supporting $A,B$. Using the same Clifford transformation to convert to a standard code, the respective fixed auxiliary labels are omitted, and the resulting two $2p$-dimensional matrices are denoted as $A_0,B_0$.

- If $r=2p$, then $B_0=I$, and there are no additional conditions for $A_0$.

- If $r<2p$, let $S=I-B_0$. It is required that $A_0$ is a projection, and each logical Pauli operator satisfying $\operatorname{tr}(A_0 W)\ne0$ acts as a single symbol on the support of $S$, i.e., $WS=S$ or $WS=-S$.

Given $p,r$, in a $2p$-dimensional code, take $A_0$ as the projection of the first half block, $B_0$ as an identity matrix in the first half block and a trace in the second half block, and any positive contraction of $r-p$. This yields an upper bound. Taking $p=2q,r=3q$ specifically yields $\Phi\le10q^3$. This is the planar target when both dots in [Section 360](proof.md#s360) are $2q$. Now $d\le8q$ is not required.

<a name="s375"></a>

## 375. A strengthened Pauli channel inequality

<a name="s375-00"></a>

Index the Pauli labels by $\Gamma=\mathbb F_2^{2n}$ and write $W_j W_i W_j=\chi_i(j)W_i$, where $\chi_i(j)\in\{1,-1\}$. The symplectic pairing is nondegenerate. If $J\le\Gamma$, let $J^\perp$ be the set of labels commuting with every label in $J$. Consider the probability distribution $\nu$ and the random Pauli channel

$$
\mathcal E(X)=\sum_j\nu_j W_j XW_j,\qquad h_i=\sum_j\nu_j\chi_i(j).
$$

Thus $\mathcal E(W_i)=h_iW_i$. Only two assumptions are needed below.

$$
0\le\nu_j\le\frac1{dp},\qquad
 h_i+h_l\le1\quad\text{ if  }W_iW_l=-W_lW_i .
 \tag{AL4}
$$

<a name="s375-01"></a>

### Theorem 40.3 (Channel form and equalities)

Under (AL4), for any positive contraction $B$ with trace $r$, let $f=\theta(1-\theta)$. Then

$$
T:=\frac1p\operatorname{tr}(B\mathcal E(B))\le s-f=m+\theta^2.
 \tag{AL5}
$$

If $\theta=0$, then equality requires that $B$ is a projection, and the $W_j$ of each $\nu_j>0$ maintains that projection unchanged. If $0<\theta<1$, then equality holds precisely when one of the following decompositions exists.

$$
B=Q+R,\quad 0\preceq R\preceq I-Q,\qquad\text{ or }\qquad
 B=Q-R,\quad 0\preceq R\preceq Q .
 \tag{AL6}
$$

Here $Q$ is a projection whose rank is an integer multiple of $p$, allowing $0,I$. It is preserved for every $\nu_j>0$ by the corresponding $W_j$. We also require $0<\operatorname{tr}R<p$, together with

$$
\nu_j=\frac1{dp}\quad\text{ for all  }\operatorname{tr}(RW_jRW_j)>0\text{  of  }j .
 \tag{AL7}
$$

<a name="s375-02"></a>

### Theorem 40.1 Derived from Channel Formulation

Take

$$
\nu_j=\frac{\operatorname{tr}(\sigma W_j A W_j)}{dp},\qquad
 h_i=\operatorname{tr}(\sigma W_i)\operatorname{tr}(AW_i)/p .
 \tag{AL8}
$$

The second form is obtained via Pauli orthogonal expansion. $\sum_j W_j A W_j=d\operatorname{tr}(A)I$, thus it is a probability distribution, and $A\preceq I$ gives the upper bound. For two anticommuting Hermitian Paulis the sum of the squares of their expectations in any state is at most one, since the two operators are linearly combined with real coefficients $a,b$, and the square is $(a^2+b^2)I$. Using this fact for $\sigma,A/p$ and then Cauchy–Schwarz, we obtain (AL4). Substituting into (AL1) gives $\Phi=p^2T$, so (AL5) yields the required inequality. At this point, (AL7) can also be written as $\Phi(\sigma,I-A,R,R)=0$.

<a name="s375-03"></a>

### Two basic bounds

For the semidefinite $R$ and any label subset $E$,

$$
\frac1p\sum_{j\in E}\nu_j\operatorname{tr}(RW_jRW_j)
 \le\frac{(\operatorname{tr}R)^2}{p^2}.
 \tag{AL9}
$$

This is the amplification of the weight of each non-negative term to its upper limit, followed by the above Pauli average. $E=\Gamma$ implies the equality to (AL7). On the other hand, $T\le\operatorname{tr}(B^2)/p\le s$ is defined in the first step by the upper bound of the Hilbert–Schmidt inner product for each term. This has established the conclusion and equality for the integer $s$. $0<s<1$ yields (AL9) from (AL5), and the equality can be expressed as $Q=0$. Any decomposition satisfying (AL6)–(AL7) yields equalities, which can also be directly verified using $T$. Below, we only need to prove the necessity of the upper bound and equalities for the non-integer $s>1$. In particular, there is $k=d/p\ge2$.

<a name="s380"></a>

## 380. A local estimate near a projection and equality

<a name="s380-00"></a>

Write

$$
U=Q(I-B)Q,\quad V=(I-Q)B(I-Q),\quad
 B=Q-U+V+O ,
$$

Here, $O$ contains only off-diagonal blocks across two spaces. $\operatorname{tr}U=pa,\ \operatorname{tr}V=pb$. Due to the compression by $B^2\preceq B$ on both sides, the square norm of the cross-blocks is at most the smaller value in $pa,pb$, hence $\operatorname{tr}(O^2)/p\le t-\delta$.

Restrict $\mathcal E$ to $\Lambda$ while preserving the original weights, resulting in a mapping $\mathcal E_\Lambda$ with mass $1-\eta$. It maintains this block structure. For the Pauli components $i$ that may appear in $O$, there must be $i\notin\Lambda$, since the Pauli operators preserving $Q$ are block-diagonal. Thus

$$
h_i^\Lambda=\sum_{j\in\Lambda}\nu_j\chi_i(j)
 =\frac1{|\Lambda^\perp|}\sum_{l\in\Lambda^\perp} h_{i+l}
 \le\min(1/2,2\eta).
 \tag{AL23}
$$

By taking the symplectic double complement, choose $l_0\in\Lambda^\perp\subseteq K$ that anticommutes with $i$. Since $K$ commutes, all $i+l$ anticommute with $l_0$ and therefore lie outside $H$, giving the corresponding $h_{i+l}\le1/2$. Also $h_{l_0}\ge1-2\eta$, so (AL4) yields the second upper bound. The equality is the Fourier expansion of the subgroup indicator.

On $\Lambda$, expand in terms of two diagonal blocks, and use (AL9) to bound the quadratic term of $U,V$. The contribution of the diagonal part to $T$ is at most

$(1-\eta)(\operatorname{rank}(Q)/p-2a)+J_2$. The cross-block section is denoted by (AL23), while $\Lambda$ is denoted by (AL20). Summing these, using $s=\operatorname{rank}(Q)/p-a+b$ and (AL19), yields

$$
T-(s-f)\le
 \eta(t-D)+\min(1/2,2\eta)(t-\delta)
 -(t-\delta)\big(1-(t+\delta)/2\big).
 \tag{AL24}
$$

If $L\ge4$, then $t\le1,\ D\ge9/4$. If $L=2,\ t\le7/10$, then $D-t\ge29/200$. In both cases, the right-hand side is maximal at $\eta=0$ or $1/4$. It is non-positive at 0, and zero only at $t=\delta$. It is strictly negative at $1/4$, because

$$
D-t>2(t+\delta-1)(t-\delta).
$$

On the right, it is at most $1/2$ at $0\le t\le1$, at most $2/25$ at $t\le7/10$, and can be expressed using the formula $2[(t-1/2)^2-(\delta-1/2)^2]$. At $t<1/2$, the symbols can be directly referenced. It decreases strictly after $1/4$.

If $L=2,\ t>7/10$, use (AL22) and the lemma in the next section. Let $P=t-D+2(t-\delta)$. By (AL24),

$$
T-(s-f)\le \eta P-(t-\delta)(2-t-\delta)/2.
 \tag{AL25}
$$

If $P<0$, use $t+\delta<2$, then the right-hand side is non-negative only when $\eta=0,\ t=\delta$ is present. If $P\ge0$, use $\eta\le A_0/(2(D-Z))$ and (AL26), then the right-hand side is strictly negative.

Therefore, under the assumed $T\ge s-f$, except for the cases already handled in [Section 377](proof.md#s377), there must be $T=s-f,\ \eta=0,\ t=\delta$. From $\eta=0$, it is known that $Q$ is preserved by all positive weight terms. Moreover, $t=\delta$ makes at least one of $U,V$ equal to zero, and $O=0$. The trace of the other is $p\delta\in(0,p)$. Taking it as $R$ gives (AL6). At this point, (AL9) must also be taken, thus obtaining (AL7). The reverse expansion yields $T=\operatorname{rank}(Q)/p+(\operatorname{tr}R/p)^2$ or $T=\operatorname{rank}(Q)/p-2\operatorname{tr}R/p+(\operatorname{tr}R/p)^2$, both of which are $s-f$. This completes the proof of Theorem 40.3, leaving only the following pure scalar verification.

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

<a name="s287"></a>

## 287. Integral orders for eight blocks and high orders for four blocks

<a name="s287-01"></a>

### Abstract

This paper continues to study Open Quantum Problems E27 [R230](references.md#r230). Considering two layers of Schmidt amplitudes, with the smaller layer having a multiplicity of the power of two $q$, and a total number of coordinates of the power of two $D$. In $D/q\ge8$, we obtain the global extremes and all optimal states for every integer order $\alpha\ge2$. $D/q=4$ yields all integer-order $\alpha\ge4$, as well as a parameter interval for the second and third orders. Any number of auxiliary qubits can be placed on both sides, and the transformation can be any complex local unitary. The finite inequalities required in the proof are given using rational interval certificates.

Let $L=D/q\ge4$, $0\le b\le1$. Each register has dimension at least $D$. Take $D-q$ amplitudes $1/\sqrt N$ and $q$ amplitudes $(1-b)/\sqrt N$, and fill the rest with zeros. Denote

$$
N=D-b(2-b)q,\quad f=1/L,\quad \lambda=D/N,\quad
 \beta=b^2q/N,\quad y=1-\beta,\quad v=2bq/N,\quad w=\lambda-1 .
$$

Arrange these amplitudes $\mu_i$ in a non-increasing order under the same binary labels, yielding $\phi=\sum_i\mu_i|ii\rangle$. Let the product of the dimensions on both sides be $G$ and $m=2\alpha$, and define

$$
F(\psi)=G^{-1}\sum_{W}|\langle\psi,W\psi\rangle|^m,\qquad
 M_\alpha=-\log_2 F/(\alpha-1),
$$

Here, $W$ iterates over all Hermitian Pauli tensor products, with each label selected as a representative.

<a name="s287-02"></a>

### Theorem 32.1

Every row in the following table satisfies

$$
\max_\psi F(\psi)=F(\phi)=
 C_*:=f+(1-f)\left[y^m+w^m+(L/2-1)v^m\right]. \tag{AD1}
$$

Maximized on all pure states in the given Schmidt spectrum. At each integer order in the table, the minimum entropy is $M_\alpha(\phi)$, and the optimal state is exactly the local Clifford orbit of $\phi$, allowing a global phase.

| Weight ratio | Integer order | Parameters of low-level amplitude |
| --- | --- | --- |
| $L\ge8$ | $\alpha\ge2$ | All $0\le b\le1$ |
| $L=4$ | $\alpha\ge4$ | All $0\le b\le1$ |
| $L=4$ | $\alpha=3$ | $0\le b\le39/50$ |
| $L=4$ | $\alpha=2$ | $0\le b\le7/10$ |

In particular, when $D=8q$, this also covers all integer orders consisting of seven equal large blocks plus one arbitrarily small block. For example, when $q=1$, it includes an octonary spectrum with seven identical large amplitudes and a seventh-rank flat limit. $q$ can be arbitrarily large. The last two lines of the four blocks provide a sufficient range. No optimal endpoints are claimed.

[Section 275](proof.md#s275) has addressed $L\ge16$ and some cases in the table. The following focuses on the remaining parameters. For reference, [Sections 160](proof.md#s160), 178, 275–285 are included in the supporting arguments. The pairing reduction (AC6) in [Section 278](proof.md#s278) indicates that only the case where the coefficient matrix is an $R\times R$ positive semidefinite matrix $M$ needs to be considered, $R\ge D$, and in this case, $G=R^2$. The pair states satisfying $F(M)\ge C_*$ are called competitive states. Our goal is to prove that each competitive state is supported within a $D$-dimensional local stabilizer code. [Section 178](proof.md#s178) provides an upper bound after compression to the code, while [Sections 283](proof.md#s283)–285 restore the equality conditions to the original two registers.

<a name="s300"></a>

## 300. Two compression deficits inside a code

<a name="s300-00"></a>

Fix $P$ and assume $0<\ell=\ell(P)\le\varepsilon$. Use a pair of conjugate-local Clifford operators to normalize the code to all-zero ancillary qubits. Represent $\tau$ as the trace divided by $D$. The same divisor applies even when the matrix acts outside the code. Write the block as

$$
A=\begin{pmatrix}X&B\\ B^\dagger&C\end{pmatrix},\qquad
 R_0=\tau X=S-\ell,\qquad V=\tau X^2=n-\ell z .
$$

Let the first $D$ non-increasing ordered eigenvalues of $A$ be $\mu'_i$, and $X$ be $\nu_i$. The min-max principle yields $0\le\nu_i\le\mu'_i\le1$. With $\mu'_i-\nu_i$ as a weight, $z$ is precisely the weighted average of $\mu'_i+\nu_i$. Therefore

$$
c\le z\le2,\qquad \ell(1-z)\le (1-c)c/4. \tag{AE2}
$$

The remainder term contributes at most $(1-c)c$ to each part due to the non-positive factor $1-\mu'_i-\nu_i$ in the preceding $3q$ term. In particular, $2\ell\le c$ holds for $z\le1/2$.

The two-layer spectrum relationship within the code $X^2=(1+c)X-cI$ generally fails after compression. Let it be

$$
Y=(1+c)X-cI,\quad E=X^2-Y,\quad p=\tau E_+,\quad d=\tau E_- .
$$

$E_+,E_-$ are non-negative matrices of the positive and negative parts, respectively. There

$$
d=p+(z-1-c)\ell,\qquad
 p\le\min\left\{\frac{\ell(2-z)}{2-c},\, c\left(\ell+\frac{1-c}{4}\right)\right\}. \tag{AE3}
$$

The first formula can be obtained by taking the trace. For each $\mu=\mu'_i,\nu=\nu_i$, there is

$$
(1-\nu)(c-\nu)_+\le\frac{(\mu-\nu)(2-\mu-\nu)}{2-c}.
$$

If $\mu=c$, after canceling $c-\nu$, use $(2-c)(1-\nu)\le 2-c-\nu$. If $\mu=1$ and $\nu<c$, use $(2-c)(c-\nu)\le1-\nu$. The sum provides an upper bound for the first term. Alternatively, $c(1-\nu)$ can be applied to the first $3q$ terms individually, and $c-\nu$ can be used for the remainder, yielding the second term.

<a name="s301"></a>

## 301. Row bounds on Paulis and a chord inequality

<a name="s301-00"></a>

Let $W_i$ be the $D$-dimensional logical Pauli matrices, $T_{ij}=\tau(XW_iXW_j)$, $h_i=1-T_{ii}$. These numbers are all real numbers. By Cauchy–Schwarz, $I-X\succeq0$, and the Pauli conjugate average,

$$
Z=1-V\le h_i\le H=2(1-R_0),\qquad \mathbb E_i h_i=1-R_0^2 .
$$

The first two bounds are obtained from $T_{ii}\le V$ and $\tau((I-X)W_i(I-X)W_i)\ge0$. Here, $Z\le0.416<1/2$, $H\le0.666$, and $H-Z=\tau((I-X)^2)\ge(1-R_0)^2>0$ also apply.

<a name="s301-01"></a>

### Lemma 33.2

For any positive contractions $X$ and $i\ne j$, there is

$$
|T_{ij}|\le\min(h_i,1/2). \tag{AE4}
$$

If $W_i,W_j$ is swapped, let $P_\pm=(I\pm W_iW_j)/2$ be such that both projection ranks are $D/2$. Then $T_{ii}\pm T_{ij}=2\tau(XW_i XW_iP_\pm)\le1$ arises, as the product of the four factors is contractional. Substituting $W_j=W_i(P_+-P_-)$ and expanding into two parts, the cross terms cancel due to the trace cyclicity. The remainder is the difference between two $\tau(X_\pm W_i X_\pm W_i)$ terms, $X_\pm=P_\pm X P_\pm$. Each term can be derived from $[0,1/2]$ using positivity and rank bounds.

If both are inversely swapped, $(W_i\pm W_j)/\sqrt2$ are self-adjoint unitary operators. Their respective diagonal values are given in $[0,1]$. Subtracting them yields $2T_{ij}$. Also denoted as $Q=I-X$, expand and use the inverse swapping property.

$$
T_{ii}\pm T_{ij}=1-2\tau Q+\tau\big(QW_i Q(W_i\pm W_j)\big)
 \le1-(2-\sqrt2)\tau Q\le1 .
$$

The last item uses $0\le Q\le I$ and the operator norm bound. This proves the lemma. $\square$

Defined for $u\in[Z,H]$

$$
k(u)=\min(u,1/2)^{m-2},\quad
 g_0(u)=(1-u)^m+k(u)[(1+c)^2(1-u)-2c(1+c)R_0+c^2-(1-u)^2].
$$

Let $D_i=\tau(X^2 W_i X^2 W_i-Y W_i Y W_i)$. By Parseval, $\sum_j T_{ij}^2=\tau(X^2W_iX^2W_i)$. Use (AE4) for off-diagonal terms.

$$
\sum_j |T_{ij}|^m\le g_0(h_i)+k(h_i)D_i .
$$

Write $D_i$ as $\tau(EW_i X^2 W_i)+\tau(EW_iY W_i)$. Due to $0\le X^2\le I$, $-cI\le Y\le I$, there is

$$
-2d-cp\le D_i\le2p+cd,\qquad
 \overline D=\mathbb E_i D_i=V^2-((1+c)R_0-c)^2 .
$$

Let $k_0=k(Z),\,k_1=k(H)$. Define $k_0$ and $k_1$ respectively. The upper bound for $\mathbb E_i k(h_i)D_i$ can be obtained using either of the following formulas:

$$
B_+=k_0\overline D+(k_1-k_0)(2p+cd),\qquad
 B_-=k_1\overline D+(k_1-k_0)(2d+cp). \tag{AE5}
$$

Substitute the upper bound of any $p$ in (AE3) into both equations, and update $d$ using the equality, which remains an upper bound.

It must also ensure that the chord connecting $Z,H$ is not less than $g_0$. The expansion of the parentheses yields $2c(1+c)(1-R_0)+(1-2c-c^2)u-u^2$. At $u\le1/2$, $(1-u)^m-u^m$ is convex, and the coefficients of all other powers are non-negative. At $u\ge1/2$, the second derivative is $m(m-1)(1-u)^{m-2}-2(1/2)^{m-2}$, which is positive over the relevant range. When crossing $a=1/2$, the convexity of each segment alone is insufficient. Appendix AE1 verifies this.

$$
(a-Z)\frac{g_0(H)-g_0(a)}{H-a}-g_0(a)+g_0(Z)\ge0 \tag{AE6}
$$

The quotient takes a right derivative at $H=a$. Therefore, the turning point is below the total chord, and both segments are below the total chord. Let $B_0$ denote the chosen upper bound on (AE5), so

$$
\frac1{D^2}\sum_{i,j}|T_{ij}|^m\le
 \frac{(H-1+R_0^2)g_0(Z)+(V-R_0^2)g_0(H)}{H-Z}+B_0 . \tag{AE7}
$$

<a name="s302"></a>

## 302. The contribution of auxiliary bits on both sides

<a name="s302-00"></a>

Let $\rho=\ell/n$, $\delta=\ell z/n$, $u=\operatorname{tr}(BB^\dagger)/N$, $s=\operatorname{tr}(C^2)/N$. Then

$$
2u+s=\delta,\qquad u+s\le\rho,\qquad
 \max(0,\delta-\rho)\le u\le\delta/2 .
$$

The first formula is given by $\operatorname{tr} A^2=N$, and the second formula is obtained through the extra-code compression of $A^2\le A$.

Divided into blocks according to the respective auxiliary calculation labels $a,b'$ on both sides, the square mass of each block in the normalized state is denoted as $w_{ab'}=\operatorname{tr}(A_{ab'} A_{ab'}^\dagger)/N$. The main block is $w_{00}=1-\delta$. First, consider the Pauli matrix with no flipping of any auxiliary bit, i.e., the auxiliary bit takes the value $I,Z$. The logical label $i,j$ is fixed, and the expectation is $T_{ij}/n+r$, where $r$ is the sum of the unnormalized expectations of all blocks other than the main block, multiplied by their respective auxiliary characters. Frequency averaging $\mathbb E r=0$, and $|r|\le\delta$. The characters in different blocks are orthogonal. Each block is then used again with the pure state Pauli square sum formula, yielding

$$
D^{-2}\sum_{i,j}\mathbb E r^2=\sum_{(a,b')\ne(0,0)}w_{ab'}^2
 \le2u^2+s^2\le \rho^2\,\mathcal V(z) .
$$

Here, the extra points are divided into three groups: only on the left, only on the right, and on both sides. The maximum value at the interval endpoints of the quadratic convex function $u$ is

$$
\mathcal V(z)=
 \begin{cases}
 z^2,&0\le z\le1,\\
 2(z-1)^2+(2-z)^2,&1\le z\le6/5,\\
 z^2/2,&6/5\le z\le2.
 \end{cases}
$$

The number of non-flipped auxiliary tags is $(R/D)^2$. When combined with the normalization factor $G^{-1}$, it exactly gives the average in the above equation. Due to $|T_{ij}/n|\le1-\delta$, the average of the linear terms in the binomial expansion is zero, and for the other terms, use $|r|^j\le r^2\delta^{j-2}$. Therefore, the increment of the non-flipped part relative to (AE7) is at most after multiplying by $n^m$.

$$
B_{\rm diag}=\ell^2\mathcal V(z)
 \sum_{j=2}^m\binom mj V^{m-j}(\ell z)^{j-2}.
$$

Choose any label of a auxiliary bit to be flipped. The probability that this bit takes the value 1 is at most $a'$ to $\rho<1/2$. By decomposing according to this bit and using Cauchy–Schwarz, the expected norm is at most $2\sqrt{a'(1-a')}\le2\sqrt{\rho(1-\rho)}$. The normalized sum of squares of all flipped labels does not exceed $1-(1-\delta)^2$, because the unflipped labels already include the squares of the mass of the main block. Therefore, after multiplying the flipped part by $n^m$, the result is at most

$$
B_{\rm flip}=\ell z(2n-\ell z)[4\ell(n-\ell)]^{m/2-1}.
$$

Both estimates are independent of the number of ancillary qubits.

<a name="s303"></a>

## 303. A rational polynomial test for compression

<a name="s303-01"></a>

### Lemma 33.3

In [Section 299](proof.md#s299), if $0<\ell(P)\le\varepsilon$, then $F(M)<C_*$.

Place

$$
J=n^m C_*=\tfrac14[n^m+3((n-b^2/4)^m+(1-n)^m+(b/2)^m)] .
$$

From (AE7) and [Section 302](proof.md#s302), if the following quantities are positive, then the lemma is proved.

$$
\begin{aligned}
 \mathcal P={}&(H-Z)(J-B_{\rm diag}-B_{\rm flip}-B_0)\\
 &-(H-1+R_0^2)g_0(Z)-(V-R_0^2)g_0(H).
 \end{aligned} \tag{AE8}
$$

Below is the complete partition and symbol test rules. Let $C_{\max}$ be the upper limit of $c$ in the table. $z$ is divided into four closed intervals according to $0,1/2,1,6/5,2$, numbered $0,1,2,3$, with allowed overlapping endpoints.

| Condition | Substitute | First variable | Second variable | $k_1$ |
| --- | --- | --- | --- | --- |
| $H\le1/2$ | $\ell=c r$ | $c\in[0,C_{\max}]$ | $r\in[0,1/4]$ | $H^{m-2}$ |
| $H\ge1/2$ | $c=\ell r$ | $\ell\in[0,\varepsilon]$ | $r\in[0,4]$ | $2^{2-m}$ |

In the second row use $r\in[2,4]$ at index zero, by (AE2). The remaining rectangles contain the feasible points. Use $B_-$ at index zero and $B_+$ at all other indices. Only in the second row, $m=4$ items 1 and 2 use the second $p$ upper bound of (AE3), while the others use the first one. Additionally, $\mathcal P$ is multiplied by the positive number $2-c$ to eliminate the denominator. For (AE6), the full $r$ interval and $z\in[0,2]$ of the second row are used. The power term of the difference quotient is a geometric series, so there is no division by zero issue.

Appendix AE1 provides a precise expansion of the above sixteen polynomials and the two inflection points conditions. If a variable has at most $d_0$ degrees on $[a_0,a_1]$, then the monomial $x^i$ has the coefficient indexed by $j$ in the $d_0$ th Bernstein basis at the normalized coordinate.

$$
\sum_{k=0}^{\min(i,j)}
 \binom ik\frac{\binom jk}{\binom{d_0}k}
 a_0^{i-k}(a_1-a_0)^k .
$$

This formula is derived from the binomial expansion and the factorial moments of the binomial distribution over unit intervals. The three coordinates are transformed sequentially, eliminating the positive common denominator. Among 16,474 coefficients, 1,818 are zero, and the rest are positive. In the first row, both $\ell>0$ and $c,r$ are positive, so the program requires that all coefficients with the highest index in both the first and second coordinates be strictly positive. In the second row, only all coefficients with the highest index in the first coordinate must be strictly positive, hence $c=0$ is allowed. The sum of weights of the selected basis functions at effective points is strictly positive. This verification includes the endpoint of $z$, and no strict loss is assumed at $\ell=0$. The lemma is proved. $\square$

<a name="s304"></a>

## 304. Tail convolution in the large-expectation group

<a name="s304-00"></a>

Now assume the opposite: each $D$-dimensional local stabilizer code has $\ell(P)>\varepsilon$. Below, $H$ is used to denote the group in [Section 288](proof.md#s288), which is generated by all Pauli labels whose expected modulus is strictly greater than $1/\sqrt2$. These labels exchange pairwise. Let $g=|H|/G$ and $p$ be the joint eigenmeasure distributions, shifting the maximum probability to zero; $x=p_0=1-t$, $C_2=\sum p_a^2$, $h=2^{1-m/2}$. Let $J_m=p^{*m}(0)$ be the sum over the convolution on the binary dual group. By the purity identity in [Sections 288](proof.md#s288)–289, if $r$ is an upper bound on non-zero probability and $r\le r_*=0.147$, then at $t\le1/2$

$$
s_0=\min(1/2,1-(x-r)^2)^{m/2-1},\qquad
 F\le gJ_m+h(1-g)C_2+s_0(1-C_2). \tag{AE9}
$$

Any $t$ can be replaced by $s_0=h$. In fact, the normalized square sum on the centralizer is $C_2$, while the group itself occupies $gC_2$. The remaining centralizer labels are controlled by an external threshold of the group. Each label not belonging to the centralizer corresponds to a non-zero exchange character $a$. The signed average of the group elements that commute with it gives $p_0-p_a$. Hence, the bound on the square sum of the inverse exchange yields $s_0$.

Each non-zero $a$ has a large expectation generator that separates $0,a$. On both sides of this generator, the smaller side has a mass less than $(1-1/\sqrt2)/2<r_*$. Thus, $p_a\le r_*$. For any $t$, each pair of convolutions $(p*p)(a)$ precisely crosses both sides, yielding $(p*p)(a)\le2r_*x$. Therefore, when $x\le1/2$,

$$
J_m\le J_4\le C_2^2+2r_*x(1-C_2),\qquad x^2\le C_2\le x^2+r_*t . \tag{AE10}
$$

Taking $s_0=h$ from (AE9) yields $F\le h+g(J_m-hC_2)$. The condition for $g$ is relaxed to $[0,1]$, and the convex upper bound for $C_2$ can be obtained by using its two endpoints.

Let $x\ge1/2$, and the smaller side must contain $a$. Write $\eta=p-x\delta_0$, $E_2=\sum\eta_a^2$, and $R_j=\eta^{*j}(0)$. When calculating $(\eta*\eta)(a)$, one term from $a$ paired with zero has disappeared. Therefore

$$
(\eta*\eta)(a)\le2r(r_*-\eta_a),\qquad a\ne0 .
$$

Let $A_0=2rr_*$. Multiply each by $\eta_a$ or $(\eta*\eta)(a)$, then sum them up to obtain $a\ne0$.

$$
R_3\le U_3=2r(r_*t-E_2),\qquad
 R_4\le E_2^2+A_0(t^2-E_2)-2rR_3 .
$$

Here $\sum_a\eta_a(\eta*\eta)(a)=R_3$. For $j\ge2$, there is also $R_j\le E_2 t^{j-2}$, due to $\|\eta*\eta\|_\infty\le E_2$. Expand $p^{*m}(0)$ and use $4x-2r\ge0$.

$$
\begin{aligned}
 J_4&\le x^4+6x^2E_2+(4x-2r)U_3+A_0t^2+(E_2-A_0)E_2,\\
 J_6&\le x^6+15x^4E_2+20x^3U_3+
 E_2t^2(15x^2+6xt+t^2).
 \end{aligned} \tag{AE11}
$$

Substitute it into (AE9), and take $C_2=x^2+E_2$. The upper bound is convex for $E_2$, so only $0,rt$ needs to be considered. Next, from the assumption of no small deficit code, a restriction on $x,r$ is derived.

<a name="s306"></a>

## 306. Two possible dimensions for a maximal group

<a name="s306-00"></a>

Take $x>1/2$ first. If $g=1$, then $d=u=0$, $a=B$. By (AE12), $B$ can only be $D$ or $D/2$, since $S^2\le n$. The probabilities of non-primary points in both cases can be further minimized with $r_*,t$.

<a name="s306-01"></a>

### $B=D$

Let the average trace of the main block be $a_0=\sqrt{nx}$. Then

$$
nx\le (L_0/2)^2,\qquad
 r_D=\frac1n\max\{(1-a_0)^2,\ a_0(S-a_0)\}. \tag{AE13}
$$

The non-unit Bell tags in the main block are controlled by $I-A$. Those containing other auxiliary tags are controlled by the sum of the maximum average trace and the remaining average trace, yielding the second term.

<a name="s306-02"></a>

### $B=D/2$

Let $a_0=\sqrt{X_0}$. Then

$$
X_0\le1,\qquad
 r_{D/2}=\frac1{2n}\max\{(L_0-a_0)^2,\ 1-a_0,\ (T-a_0)^2/4\}. \tag{AE14}
$$

The other individual blocks form a straight line with the main block, so the average trace of each other block is at most $L_0-a_0$. The main block has no unit label, or the label connecting the main block with other blocks is $I-A$, and the modulus square is at most $1-a_0$. If two different other blocks are connected, the product of the average traces is at most $(T-a_0)^2/4$. During verification, the larger of the two upper bounds in the feasible dimensions is used.

<a name="s307"></a>

## 307. Common labels for a group of relative size one half

<a name="s307-00"></a>

When $g=1/2$, $d=1,u=0$. If $X_0\le TL_0/2$, retain $r=\min(r_*,t)$. Otherwise $X_0>TL_0/2=2S(S-\varepsilon)\ge1.0005$. The dimension $B\le D/2$ has been excluded by (AE12). If $B=2D$, then $a=D$. Each common label block itself is a $D$-dimensional code. The maximum probability is given by the sum of the squares of the two averages divided by $n$. Each average is at most $S-\varepsilon$, and the total is at most $S$, hence $X_0\le TL_0/2$. If $B\ge4D$, then from (AE12) we obtain $x\le1/2$.

Therefore, only $B=D$ and $a=D/2$ remain. Let the two average traces at the principal and auxiliary labels be $U\ge V_0$. There are $U^2+V_0^2=X_0$, $U\le1$, and $U+V_0\le L_0$. Since $X_0>L_0^2/2$, there must be $U>L_0/2$. Convexity yields $X_0\le1+(L_0-1)^2$. Definition

$$
u_*=\frac{L_0+\sqrt{2X_0-L_0^2}}2,\quad
 v^*=L_0-u_*,\quad v_*=\sqrt{X_0-1},\quad M_*=T-1-v_* .
$$

From $X_0\le U^2+(L_0-U)^2$ we get $U\ge u_*$, and from $U\le1$ we get $v_*\le V_0\le v^*$. When the square sum is constant, $U+V_0$ does not increase with the increase of the larger one $U$, so $U+V_0\ge1+v_*$. The sum of the average traces at all other auxiliary labels is at most $M_*$. Therefore it can be used

$$
r_{1/2}=\frac1{2n}\max\left\{M_*^2,\ (1-u_*)^2+(v^*)^2,\
 2(1-u_*)(1-v_*),\ 1-u_*+v^*M_*\right\}. \tag{AE15}
$$

In the case where neither the left nor right auxiliary tag corresponds to a main tag, both are main tags but the common bit is not flipped and the Bell tag is not unit. Both are main tags and the common bit is flipped. Exactly one main tag. For the last case, the item connected to $U$ is denoted as $I-A$, and the item connected to $V_0$ is denoted as $A$. The remaining items are directly given by the segmentation boundaries in [Section 305](proof.md#s305).

<a name="s308"></a>

## 308. Dimension restrictions for two smaller groups

<a name="s308-00"></a>

When $g=1/4$, $(d,u)=(2,0)$, or $(0,1)$. There must be

$$
X_0\le\max\{1+2(L_0-1)^2,\ 1+(T-1)(L_0-1),\ T^2/2\}. \tag{AE16}
$$

If $B\le D/2$, then $X_0\le1$. If $a\ge D$, then $X_0\le T^2/2$ is obtained from (AE12). If $B=D$, all projection singular values can be divided into four constant-value blocks of length $D/4$, and the value of each block is denoted as $s_i$. These values are less than or equal to 1, and $\sum s_i\le4(S-\varepsilon)=2L_0\in[2,3]$. Under the upper limit of the sum, moving the mass to a larger coordinate until saturation yields $\sum s_i^2\le 2+(2L_0-2)^2$, hence $X_0\le1+2(L_0-1)^2$.

The remaining ones are $B=2D$, $a=D/2$, $(d,u)=(2,0)$. The sum of the four average traces of the main and auxiliary tags is at most $T$, and the sum of any two is at most $L_0$. If the maximum value is $w\le L_0/2$, the square sum is $X_0\le TL_0/2$. Otherwise, the remaining values are at most $L_0-w$.

$$
X_0\le w^2+(T-w)(L_0-w).
$$

This formula is convex on $[L_0/2,1]$, and the endpoints give the bounds listed in (AE16).

When $g=1/8$ and $m=4$, $c\le0.10,\ t\le0.01$ must also be excluded. At this point, $(d,u)=(3,0)$ or $(1,1)$ applies. Let $A'=\Pi A$ be the joint projection with the highest probability, and there is $\|A-A'\|_F^2=Nt$. If $B\le D/2$, (AE12) contradicts $x\ge0.99$. If $a\ge D/2$, then the non-increasing singular values of $A'$ must be equal at the last $D/2$ coordinates of the original spectrum. According to the lower bound of the squared singular value distance, $t\ge (1-c)^2/(8n)>0.01$. Thus, only $B=D$ or $B=2D$ remain. The former is obtained from the kernel norm and operator norm, which yields $nx\le S-\varepsilon$, contradicting $x\ge0.99$.

At $B=2D$, there must be $(d,u)=(3,0)$, $a=q$. The eight singular values of $A'$ are given by eight common labels. Select the three largest ones, and use an affine plane containing these three distinct labels along with a fixed auxiliary label to form a $D$-dimensional code $P$. This selection does not require the left and right labels to be identical. By the singular value distance bound and the triangle inequality, the square sum of $A'$ outside the first three blocks is at most divided by $D$ equal to $(c/2+\sqrt{nt})^2$. $P$ and $\Pi$ on the left side are exchanged, hence

$$
\frac{\operatorname{tr}(PA)}D
 \ge\frac{\|PA\|_F^2}D\ge\frac{\|PA'\|_F^2}D
 \ge nx-(c/2+\sqrt{nt})^2 .
$$

That is $\ell(P)\le S-nx+(c/2+\sqrt{nt})^2<0.052<\varepsilon$, which contradicts the contrapositive. Here, $S\le0.775,\ 0.75\le n\le0.7525$ is used.

When $m=6,g\le1/8$ or $m=4,g\le1/16$, directly use $F\le h+(1-h)g$. This is derived from the fact that the moment indexed by $m$ within the group does not exceed the square moment.

<a name="s309"></a>

## 309. Interval covers and cross-checks

<a name="s309-00"></a>

The parameters for Appendix AE2 are $(c,t)$. For the two $m$, take the entire $c$ interval within the table. First, verify on $t\in[1/2,1]$ that the upper bound given by (AE10) is strictly less than $C_*$, denoted as $j=0$ in the table. Then, on $t\in[0,1/2]$, take $j=1/g=1,2,4,8$ and the unified upper bound for $j\ge16$. $t=1/2$ that overlaps with the previous range has been handled by (AE10). The intervals marked as geometrically excluded are directly excluded by the necessary conditions in [Sections 306](proof.md#s306)–308 or the minor proof of $g=1/8$. All remaining intervals verify strict loss.

| $m$ | $j$ | Number of terminal intervals | Among which the geometric exclusion | The deepest binary division | The minimum authentication margin for the remaining last segment is multiplied by $10^{12}$ and rounded up. |
| --- | --- | --- | --- | --- | --- |
| 4 | 0 | 298 | 0 | 12 | 26,705,901 |
| 4 | 1 | 1,237 | 50 | 18 | 4,198,382 |
| 4 | 2 | 596 | 56 | 15 | 2,100,914 |
| 4 | 4 | 586 | 99 | 18 | 1,582,267 |
| 4 | 8 | 89 | 10 | 13 | 47,642,915 |
| 4 | $\ge16$ | 5 | 0 | 3 | 2,995,041,570 |
| 6 | 0 | 42 | 0 | 11 | 177,988,285 |
| 6 | 1 | 540 | 25 | 13 | 19,197,262 |
| 6 | 2 | 93 | 17 | 10 | 211,430,120 |
| 6 | 4 | 42 | 9 | 8 | 1,607,353,137 |
| 6 | 8 | 2 | 0 | 1 | 4,969,349,753 |
| 6 | $\ge16$ | 1 | 0 | 0 | 33,132,911,979 |

The endpoints of each interval are integers multiplied by $10^{-12}$. Multiplication and reciprocals are rounded to the nearest integer, square roots are enclosed between integer square roots, and the squares of adjacent integers are checked. All judgments use large integers. For (AE13)–(AE15), first obtain the upper bound of the second largest probability that is valid for the entire rectangle, then take the minimum with respect to the upper endpoints of $r_*$ and $t$ to form the unified $r$. Replacing $s_0$ with the upper endpoint of $s_0$ corresponding to (AE9) is valid, due to the actual $1-C_2\ge0$. Subsequently, (AE11) is used, and two endpoints are taken with $E_2=0,rt$. If the rectangle crosses the boundary of [Section 307](proof.md#s307), try not to apply the improved general estimate for that section. The interval that has not been passed uses alternating binary search $t,c$, while only the row relying on $c$ uses binary search $c$. If the depth limit is reached but the test fails, an error will be reported. All 3,531 endpoints in the table pass.

Since $g$ is the reciprocal of a power of two, the above discussion is complete. Therefore, every competitive state must have a $D$-dimensional stabilizer code satisfying $\ell(P)\le\varepsilon$. Lemma 33.3 forces $\ell(P)=0$. From $A\succeq0$, we obtain $A=PAP$, and the extra parts completely disappear. After standardizing the code-local Clifford, the ancillary qubits are in a definite zero state, without changing the normalized Pauli moments. The equivariant upper bound in [Section 178](proof.md#s178) is (AE1). [Section 283](proof.md#s283) identifies the low-spectrum projection within the code as a stabilizer code, and [Sections 284](proof.md#s284)–285 recover the Clifford extension of the general complex state via paired equalization. In this step, only positive support is used at $c=0$, and the inverse operation is not applied to zero amplitude. Together with the other parameters covered in [Section 287](proof.md#s287), Theorem 33.1 is established. $\square$

<a name="s309-01"></a>

### The second set of calculations

Independent complex calculation program: Direct computation of rational values for (AE6) and (AE8). After clearing the denominator for (AE8), the total number of operations $(c,\ell)$ is at most $2m+3$, and the number of operations $z$ is at most $m+1$. This can be verified by multiplying the numerator of (AE7), $\mathcal V$ segments, and (AE5) term by term, so (AE6) also satisfies this bound. After substitution in the table, the respective numbers of operations for both terms remain no more than $2m+3$. For each unitized variable $v$, after interpolation at equally spaced nodes and multiplication by $v=t'/(1+t')$ and $(1+t')^{d_0}$, the resulting power coefficients are Bernstein coefficients multiplied by positive binomial coefficients. This procedure checks 26,208 coefficients in a single execution time, and individually verifies groups of strictly positive indicators. The program also uses exact fractions with denominator $10^9$ for outer bounds and monotonic bounds, as described in [Sections 304](proof.md#s304)–308. A total of 3,137 passing endpoints are obtained. Both calculations cover complete closed intervals, and since the upper bounds are implemented differently, the number of endpoints does not need to be the same. Both implementations use the same analytic reduction. Their output tests only the resulting finite inequalities.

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

<a name="s311"></a>

## 311. Staircase spectra with one missing block at the first drop

<a name="s311-01"></a>

### Abstract

For a given bipartite Schmidt spectrum, can changing the Schmidt vectors on both sides lower the order-two stabilizer Rényi entropy below that of the nonincreasing computational-basis arrangement? We give the minimum and all optimizers for spectra allowing arbitrarily many levels, unbounded rank and arbitrarily many ancillary qubits. The key estimates are sharp bounds for a common projection occupying four, six or seven vertices of an affine cube. The seven-point estimate needs control of the moment after removing one factor. Direct interpolation loses the sharp constant. We use a joint measurement of commuting Paulis to identify a code subspace and then bound the higher-order contribution from outside it.

Let $d_A,d_B$ denote the dimensions of the two qubit registers. They may differ. In local dimension $d$ denote by $\mathcal P_d$ the Hermitian Pauli representatives obtained as tensor products of $I,X,Y,Z$. Define

$$
F_2(\psi)=\frac1{d_A d_B}\sum_{P\in\mathcal P_{d_A},\,Q\in\mathcal P_{d_B}}
 |\langle\psi,P\otimes Q\,\psi\rangle|^4,\qquad M_2(\psi)=-\log_2 F_2(\psi).
$$

The non-negative Schmidt amplitudes are denoted in a non-increasing order as $\mu_0\ge\cdots\ge\mu_{R-1}>0$, with a squared sum of 1, followed by zero padding. $\mathcal S=\{j\ge1:\mu_{j-1}>\mu_j\}$ represents the last descending step $R$. The ground state is denoted as $\phi_\mu=\sum_{j<R}\mu_j|j,j\rangle$, with binary numbering on both sides and higher bits padded with zeros.

<a name="s311-02"></a>

### Theorem 34.1

Let $D,q$ be all powers of two, $L=D/q\ge4$. Assume

$$
r=\min\mathcal S=D-q,\qquad
 \mathcal S\setminus\{r\}\ \subseteq\ \{D,2D,4D,8D,\ldots\}. \tag{AF1}
$$

Take any $d_A,d_B\ge R$. Among all the complex unitary transformations of the above spectrum,

$$
\max_\psi F_2(\psi)=F_2(\phi_\mu)=
 \sum_{f:\mathbb F_2^3\to\mathbb F_2^n\ \mathrm{affine}}
       \prod_{v\in\mathbb F_2^3}\mu_{f(v)},\qquad
 \min_\psi M_2(\psi)=-\log_2 F_2(\phi_\mu). \tag{AF2}
$$

Here, $2^n\ge R$ is sufficient. The affine mapping allows for degeneracy. The equal sign state is precisely obtained via the Clifford unitary on both sides and the overall phase, as described in $\phi_\mu$. A Clifford unitary refers to a conjugate action that preserves the Pauli group’s unitary properties.

For example, the following table uses $a^{[k]}$ to represent $k$ amplitudes $a$, and each row is divided by the indicated normalization factor. The first row drops at 7, the second row drops at 6, and the third row exceeds 8.

| Amplitude list | Normalization factor | Spectral drops | Maximum $F_2$ |
| --- | --- | --- | --- |
| $5^{[7]},3,1^{[8]}$ | $\sqrt{192}$ | $7,8,16$ | $947477/1179648$ |
| $7^{[6]},4^{[2]},2^{[8]},1^{[16]}$ | $\sqrt{374}$ | $6,8,16,32$ | $706940701/1222830961$ |
| $7^{[6]},4^{[10]},1^{[16]}$ | $\sqrt{470}$ | $6,16,32$ | $2058849181/3049800625$ |

[Section 263](proof.md#s263) requires that every spectral drop be a power of two. Theorem 33.1 in [Section 299](proof.md#s299) allows the first spectral drop to be $D-q$, followed by at most one more descent, which can only occur at $D$. This theorem permits any number of dyadic drops thereafter. This section treats only order two. The proof uses the flat endpoint of Theorem 33.1, included in the supporting arguments. The general E27 [R230](references.md#r230) still has unresolved spectra.

<a name="s315"></a>

## 315. Second and third moments on a centralizer

<a name="s315-00"></a>

Let $E_c=(dr)^{-1}\sum_{\gamma\in\mathcal C}u_\gamma^2$. Restrict the Fourier transform on $\mathcal C$, with frequencies being co-parallel with those in $H$. Due to orthogonality and $|\mathcal C|/(dr)=1/B$,

$$
\frac1{dr}\sum_{\gamma\in\mathcal C}u_\gamma=C,\qquad
 E_c=\frac1B\sum_{\xi\in\Gamma/H}\pi(\xi)^2 . \tag{AF11}
$$

Here, $\pi(\xi)$ represents the mass of the entire coset. The principal coset has a mass of $BC$, while the other cosets each have a mass of at most $BM$, where

$$
M=\max\{(1/B-x)^2+\rho t,\ 2x\rho\},\qquad
 E_c\le\min\{C,\ BC^2+M(1-BC)\}. \tag{AF12}
$$

To prove the coset bound, write $P_{ij}$ in blocks according to auxiliary labels. Fix the auxiliary flip $z$ and logical Pauli $U$, and only change the auxiliary characters within the cosets. Remove the unit modulus phases of each term, and using Parseval, the coset mass can be expressed as

$$
B\sum_i |\operatorname{tr}(P_{i,i+z}U)/r|^2.
$$

When $z=0$ and not a principal vector, $U$ has no trace. The principal block contributes at most $(1/B-x)^2$, and the remaining sum is at most $\rho t$. When $z\ne0$, the decomposition is $P_{ij}=V_i V_j^\dagger$. Using the Hilbert–Schmidt inequality for the two factors, each square can be controlled at $p_i p_{i+z}$, and then the convolution boundary in [Section 314](proof.md#s314) can be applied.

$\mathcal C$ Outside is $u\le f$, thus the simplest boundary is $V\le C+f^2(1-C)$. Within $\mathcal C$, for any $\lambda\ge0$ expansion, $(1-u)(u-\lambda)^2\ge0$ is used. Outside, $u^3\le f u^2$ is applied, yielding

$$
V\le(1+2\lambda-f)E_c+fE-(2\lambda+\lambda^2)C+\lambda^2/B . \tag{AF13}
$$

Here, $f$ can be relaxed to any larger upper bound not exceeding 1.

When $g=1$ and $x$ approach 1, there is another valid bound. Let $X=P_{00}$ be the dimension of the principal block, and $D$ be its dimension. For $\gamma\in\mathcal C$, the contribution on the principal block is at least $2rx-D$, due to $\operatorname{tr}((I-X)U(I-X)U)\ge0$. The overall contribution of the remaining diagonal large blocks is non-negative. The sum of the two cross terms between the main block and the remaining blocks is at least $-2rt$. This is because the square of the Hilbert–Schmidt norm of the off-diagonal rectangular blocks is at most the trace of the remaining block $rt$. Therefore $u_\gamma\ge\ell=1-w-4t$. If $\ell\ge0$, on $[\ell,1]$ using $u^3\le(1+\ell)u^2-\ell u$, and externally using $u^3\le(1+\ell)u^2$, we obtain

$$
V\le (1+\ell)E-\ell C. \tag{AF14}
$$

<a name="s316"></a>

## 316. Partitioning the outcome probabilities

<a name="s316-00"></a>

The goal is to prove $E\le E_*$, $V\le V_*$, and all of them have $V<K$, except for $g=1,\ t<1/25$. Finite limits are expressed using rational numbers. All parameter intervals are provided below. For the verification method for finite polynomials, see [Section 320](proof.md#s320).

<a name="s316-01"></a>

### The main probability is at most half

If $x\le1/2$, then $C\le x^2+\eta(1-x)\le0.324$, hence $V\le1/4+3C/4<5/9$. By (AF9),

$$
J-C/2\le\min\{C/2,\ C^2+2\eta x(1-C)-C/2\}\le\eta x .
$$

In $C\le2\eta x$, use the first term. For the remaining interval $[2\eta x,x]$, check the convexity at both ends for the second term. By $Bx\le1$, there is $E\le1/2+\eta<7/9$. If $g\ge4$, then $x\le1/(sg)\le1/3$, which is the case here.

<a name="s316-02"></a>

### Large groups

Only $x\ge1/2$ remains to be considered. If $g=2,\ L\ge8$, then $x\le4/7$. There is $C^2+2\eta x(1-C)-C/2<1/8$ at both ends of $3/7\le t\le1/2$ and $C=x^2,x^2+\eta t$, and convexity holds in between. Therefore, $V\le E<1/2+B/8\le3/4$. When $g=2,\ L=4$, only $t\ge1/3$ needs to be considered, as shown in the table below.

<a name="s316-03"></a>

### Small group

If $g\le1/2$, then $E\le1/2+B/2\le3/4$ can be obtained from $J\le C\le1$. When $L\ge8$, this also yields $V\le E<K$. The $V$ estimate for $L=4$ will be discussed in [Section 317](proof.md#s317).

<a name="s316-04"></a>

### $g=1$ and close to the main block

Write $J_0=(1+(1-2t)^4)/2$. When $w=1/3,\ 0\le t\le1/25$, take $(w+2t)^2\ge4tx$. Take $a=(w+2t)^2$. When $0\le w\le1/7,\ 0\le t\le1/10$, take $a=\max((w+2t)^2,w^2+4tx)$. From (AF10), (AF14),

$$
E\le \frac{J_0+a(1+w-x^2)}{1+w}=E_0,\qquad
 V\le (1+\ell)E_0-\ell x^2=V_0 . \tag{AF15}
$$

In the above rectangle, after $(E_*-E_0)/t$ and $(V_*-V_0)/t$ cancel $t$, both are strictly positive. When the maximum value is reached, both cases are checked separately. When $w\le1/7$ and $1/25\le t\le1/10$ occur, $V_0<K$ is also verified. Therefore, when $t$ is positive, the two moments are strictly less than the optimal value.

<a name="s316-05"></a>

### External interval

To write the polynomial used, it is stipulated that row I in the table uses $J_0$ and $f'=4tx$, and $A$ in (AF10) is replaced by $(1/B-x+t)^2$ and $f'$ respectively. Row II uses $J'=C^2+2\eta x(1-C)$ and $A=f'=1/2$. Let $E'$ be the corresponding (AF10) right-hand side, and $V'$ be the expression after replacing $f,E$ in (AF13) with $f',E'$. When an upper bound $E_c$ is required, "subgroup" refers to the substitution of each of the two terms that form $M$ in the second upper bound of (AF12), and "$C$" refers to the direct substitution of $C$. In the table, $z_0=1/25$.

| $g$ | $s$ | $t$ Interval | Row type | $\lambda$ | $E_c$ | Verification |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | $3/4$ | $[z_0,\eta]$ | I | $1/2$ | Weyl group | $E'<7/9,\ V'<5/9$ |
| 1 | $3/4$ | $[\eta,1/4]$ | II | $1/4$ | Weyl group | As above |
| 1 | $3/4$ | $[1/4,1/3]$ | II | $1/10$ | Weyl group | As above |
| 1 | $3/4$ | $[1/3,1/2]$ | II | $0$ | $C$ | As above |
| 2 | $3/4$ | $[1/3,1/2]$ | II | $1/3$ | Weyl group | As above |
| 1 | $7/8$ | $[1/10,\eta]$, $[\eta,1/2]$ | I, II | — | — | $E'<3/4$ |
| 1 | $[15/16,1]$ | $[1/10,\eta]$, $[\eta,1/2]$ | I, II | — | — | $E'<4/5$ |

All functions are convex with respect to $C$, so they can be checked at both ends of $x^2,x^2+\rho t$. Only at the actual feasible points is $1-BC\ge0$ used to select the larger branch, and then the polynomials over the entire relaxed interval are examined separately. After fixing $C$ in the last row, $B=s$ is also convex. The only term requiring a kernel consideration is $(1/B-x+t)^2(1-BC)$, and its second derivative is $2[3-B(2x-2t+C)]/B^4\ge0$. Therefore, only $15/16,1$ needs to be substituted. Up to this point, all regions have been covered, except for one branch of the small group.

<a name="s317"></a>

## 317. Binary rearrangement for small groups

<a name="s317-00"></a>

Only $L=4,\ g\le1/2$ remains. Set $h'=h/2$, which is a positive integer. At this point, $\sum_i a_i=d/r=8h'/3$. Prove $V<5/9$.

<a name="s317-01"></a>

### Reordering Principle

For three nonnegative functions on a binary vector space consider the trilinear form

$$
\mathcal T(a,b,c)=\sum_{i,j}a_i b_j c_{i+j}
$$

Sorting each list in decreasing order of value along increasing binary labels cannot decrease the sum. Fix the non-zero difference $z$. Using its highest non-zero bit as the main bit, each pair $\{i,i+z\}$ is represented by the end with zero as the main bit. These representatives form a subspace. Place the larger value at the representative in every pair of each list. A triple of pairs contributes only when the representatives sum to zero. In that case the even-parity contribution is half the sum of the product of the three pair sums and the product of the three signed differences. Sorting preserves the former and replaces the latter by its absolute value. Repeatedly select differences with reverse order, strictly reducing the sum of the three position-weighted values each time. Since the permutations are finite, the process terminates in a completely non-increasing order. If $b,c$ are already in nonincreasing order, then the convolution $b*c$ is also in a non-increasing order, because when comparing pairs of positions along any difference, the convolution difference is the sum of the products of non-negative differences between each pair. Therefore, a sequence in a non-increasing order with the same total amount and a larger prefix sum at each step can be used to replace the three slots, and the conclusion is obtained through partial summation.

<a name="s317-02"></a>

### Upper Envelope

Using $h'$ as the length unit, select integers $p$ and height $\kappa$. Use a vector with heights from left to right being 1, $1/2$, and $\kappa$, with a boundary at $p/32$ and 3 units, and truncation at a total of $8/3$ units. The following two conditions ensure that this vector has primary order control $a$.

$$
\sum_i(a_i-1/2)_+\le ph'/64,\qquad
 \#\{i:a_i>\kappa\}\le3h'\ \ \text{ when  }\kappa<1/2 . \tag{AF16}
$$

This is because the first paragraph uses $a_i\le1$, the second paragraph uses excess, the third paragraph uses height limitation, and the last paragraph uses total amount.

If $g\le1/4$, at most $h'/2$ positions exceed $1/2$, then take $p=16,\kappa=1/2$. If $g=1/2$, then $|H|=h'$. When $t\le0.14$ occurs, the absolute expectation of all characters in $H$ is at least $1-2t$, and the square exceeds $1/2$. Thus, the excess is exactly $h'(C-1/2)$. In $0.04\le t\le0.14$, use $C\le x^2+t^2$. In $t\ge0.14$, use $(a_i-1/2)_+\le a_i/2$ and $C\le x\le0.86$. And $p=28,\kappa=1/2$ can also be used.

The remaining $g=1/2,\ i/100\le t\le(i+1)/100,\ i=0,1,2,3$. Still using $C\le x^2+t^2$ yields $p=32-i$. Take $\kappa=(2/3+(i+1)/100)^2$. The items with flipped auxiliary labels cannot reach that height according to $4tx$. For items without flipping, if two different non-primary subspaces each have a component exceeding that height and represent mutual exchange, then select the favorable signs for each, and the probability of jointly satisfying both signs is strictly greater than $2/3+t$ by the union bound. However, the dimension of the main block is $2D$, and the two logical Pauli operators are independent. The dimension of the combined eigenspace is $D/2$, occupying a mass of at most $D/(2r)=2/3$ under $P/r$. The extent outside the block is at most $t$, which is contradictory. Therefore, different non-main conjugates representing the ultra-high terms must exchange oppositely pairwise. The sum of squares of three such conjugates is at most 1, and $3\kappa>1$. Thus, at most two non-main conjugates exist. Adding $H$ itself, we obtain (AF16).

<a name="s317-03"></a>

### Division by Remainder and Truncation

Taking $a$ and a constant 1 on a 32-element binary group, performing a tensor product with triality and multiplying by the square of the total quantity $32^2$, yields a constant ratio $V$. If necessary, the group is treated as a subspace of a larger group with zero outside the complement. Here, each length unit is $32h'$, divided into 32 small blocks of length $h'$, and all boundaries are aligned. First, fill the height of the last incomplete small block from left to right as fully as possible, which is the required upper bound for the main order. When calculating the three-line structure, this small block can be replaced by the average value. Its block number is non-zero, and not all three slots will fall within that block. When two slots are in that block, the third slot falls into the zero-th block of the constant value. When only one slot is in that block, the other two slots also belong to the constant value block respectively. Therefore, their internal arrangement and distribution have no impact. After removing the common block length squared, the calculation for 256 slots in Appendix AF2 is obtained. The last column in the table is truncated toward zero, used only for indicating the result. Strict comparison is performed on integers.

| $p$ | $90000\kappa$ | $\lfloor10^9 V_{\rm bound}\rfloor$ |
| --- | --- | --- |
| 32 | 41209 | 554983768 |
| 31 | 42436 | 552307320 |
| 30 | 43681 | 549910717 |
| 29 | 44944 | 547788539 |
| 28 | 45000 | 540161132 |
| 16 | 45000 | 459960937 |

The maximum value is less than $0.554984<5/9$. This completes the last branch of [Section 316](proof.md#s316).

<a name="s323"></a>

## 323. Multiple drops at nondyadic positions

<a name="s323-01"></a>

### Abstract

Can local unitaries lower the order-two stabilizer Rényi entropy below the ordered computational-basis value at fixed Schmidt spectrum? For a family allowing arbitrarily many drops at indices other than powers of two, unbounded rank and arbitrarily many ancillary qubits, we prove optimality and characterize equality. The main tools are operator inequalities. After replacing the projection at one vertex of an affine cube with an arbitrary density matrix, the sharp bounds for three, five, six or seven other vertices still agree with those for ordered projections. We first present the recursion from these inequalities to the main theorem, and then use Pauli joint measurement and the inclusion-exclusion proof on the seven-point plane to prove the inequalities.

For two qubit registers of dimensions $d_A,d_B$ let

$$
F_2(\psi)=\frac{1}{d_A d_B}\sum_{W_A,W_B}|\langle\psi,W_A\otimes W_B\,\psi\rangle|^4,
 \qquad M_2(\psi)=-\log_2 F_2(\psi).
$$

The sums over each side are Hermitian Pauli matrices composed of $I,X,Y,Z$ tensor products. The sum of the non-increasing order non-negative Schmidt amplitudes $\mu_0\ge\cdots\ge\mu_{R-1}>0$ equals 1, with trailing zeros added. Including the last descent $R$, let it be

$$
\mathcal S=\{j\ge1:\mu_{j-1}>\mu_j\},\qquad
 \phi_\mu=\sum_{i<R}\mu_i |i,i\rangle.
$$

The labels are arranged as binary integers, and short labels have zeros padded in the high bits. The Clifford unitary representation preserves the unitary properties of the Pauli group.

<a name="s323-02"></a>

### Theorem 35.1

For each $r$ that is not a power of two in $\mathcal S$, let $D$ be the smallest power of two strictly greater than $r$, $q=D-r$. For each such $r$, it is required that $q$ is a power of two and satisfies

$$
\begin{cases}
 D\ge4q,&r=\min\mathcal S,\\
 D\ge8q,\quad \max(\mathcal S\cap[1,r))\le q,&r>\min\mathcal S .
 \end{cases} \tag{AG1}
$$

The points of dyadic decrease are not subject to additional conditions. Given this spectrum, any $d_A,d_B\ge R$ can be chosen. Under all complex locally finite unitary transformations,

$$
\max F_2=F_2(\phi_\mu)=
 \sum_{f:\mathbb F_2^3\to\mathbb F_2^n\ {\rm affine}}\ \prod_{v\in\mathbb F_2^3}\mu_{f(v)},
 \qquad
 \min M_2=-\log_2 F_2(\phi_\mu). \tag{AG2}
$$

Take any $2^n\ge R$, allowing degenerate affine maps. All optimal states are obtained via the Clifford unitary on each side and the overall phase, as in $\phi_\mu$.

For example, any finite prefix of $1,7,56,448,\ldots$ can serve as a set of spectral drops. Here, $a^{[j]}$ denotes $j$ copies of $a$. Each row is normalized by dividing by the indicated factor. The last row contains two non-polyynomial spectral drops, none of which are the first spectral drop.

| Amplitude | Normalization factor | $\mathcal S$ | Maximum $F_2$ |
| --- | --- | --- | --- |
| $7,5,3^{[12]},1^{[2]}$ | $\sqrt{184}$ | $1,2,14,16$ | $5093201/8954912$ |
| $6^{[3]},2^{[25]}$ | $\sqrt{208}$ | $3,28$ | $9862/28561$ |
| $7,5^{[6]},2^{[49]},1^{[8]}$ | $\sqrt{403}$ | $1,7,56,64$ | $12097502197/26376683281$ |

[Section 311](proof.md#s311) allows the first spectral drop to be of the form $D-q$, followed by all powers of two. The constraint that it must appear only once and be at the beginning is removed, but as a cost, a spacing (AG1) is required for subsequent non-power-of-two spectral drops. For example, $2,7,8$ does not meet this condition, because there is already a spectral drop greater than 1 before 7. Generally, E27 [R230](references.md#r230) remains open.

<a name="s328"></a>

## 328. Locating the region that requires direct compression

<a name="s328-00"></a>

Below, (AG3) is reduced to $g=1,\ 0\le t\le0.08$. All finite decimals are treated as exact fractions. The AG1 program uses the rational Bernstein computation described in [Section 334](proof.md#s334), and all intervals contain endpoints.

<a name="s328-01"></a>

### Three-point system

$G\le\sqrt E$. If $g\ne1$ or $t\ge0.10$, [Section 316](proof.md#s316) states that $L=D/q=8$ at $E\le3/4$ and $L\ge16$ at $E\le4/5$ are strictly less than $m_3^2$. If $g=1,\ 0.08\le t\le0.10$, using (AF10), then

$$
E\le \frac{J_0+\max((w+2t)^2,4tx)(1+w-x^2)}{1+w},\qquad
 J_0=(1+(1-2t)^4)/2 .
$$

The right side is less than $m_3^2$. See Group G in AG1.

<a name="s328-02"></a>

### The five-point system is sufficient to control the external areas of the remaining three systems

There is $m_5\ge m_6\ge m_7>0.615$ for $0\le w\le1/7$. The first two comparisons are also obtained using the ordering state amplification factor. Therefore, $Z_5\le m_7$ only needs to be proven outside the direct compression region. From (AG6)–(AG8),

$$
Z_5\le\min\{E,\ C+f^2(1-C)\}. \tag{AG10}
$$

Here, the centralized subparts contribute at most $\min(C,V_c)$, and external components contribute at most $f^2(1-V_c)$. If $g\ge2$, then $x\le4/7$, and thus $C\le x^2+\eta(1-x)<0.39$—which is sufficient. If $g\le1/2$, then $E\le BJ+(1-BC)/2\le(1+B)/2$. This reaches $3/4<m_7$ at $L\ge16$, and $39/64<0.615$ at $L=8,\ g\le1/4$. Only $g=1$ and $L=8,\ g=1/2$ remain. All $g$ are integer powers of 2.

<a name="s328-03"></a>

### $g=1$

At this point, $B=1/(1+w)$. If $t\ge0.35$, then from $x\le0.65$ and (AG8), we obtain $C\le0.65^2+0.147\cdot0.35$. Substitute it into (AG10) to complete the calculation. For the remaining intervals, use both upper bounds.

One is within $\mathcal C$, $u\ge\ell=1-w-4t$. The two contractions on the main block have the same trace $rx$, and the product trace is at least $2rx-D$. The product trace of the residual blocks is non-negative, and the cross terms sum up to at most a loss of $2rt$ according to the Hilbert–Schmidt inequality, see [Section 315](proof.md#s315). This argument also allows the second compression to be taken conjugate. When $\ell\ge0$,

$$
Z_5\le U-\ell^2(1/B-V_c)+f^2(1-V_c). \tag{AG11}
$$

This is the quadratic term and subtraction of $u^2(1-v)$ within the centered substructure. Secondly, take $a=f^2$. Within the centered substructure, use $(u^2-a)_+\le(u-a)^2/(1-a)$. Outside, use $u^2\le a$. Thus, we obtain

$$
Z_5\le a+\frac{U-2a C+a^2/B}{1-a}. \tag{AG12}
$$

These two expressions allow the use of the larger upper bound of $f$, provided it is less than 1. AG1 verifies that the values on the right side of the table are strictly less than $m_7$, where $w$ covers the entire $[0,1/7]$.

| $t$ Interval | The formula used | $R_0$ | $f$’s upper bound | Substitute |
| --- | --- | --- | --- | --- |
| $[0.08,0.115]$ | (AG11) | $t$ | $4tx$ | $V_c=0,x$ |
| $[0.115,0.147]$ | (AG12) | $t$ | $4tx$ | $a=(4tx)^2$ |
| $[0.147,0.35]$ | (AG12) | $0.147$ | $1/2$ | $a=1/4$ |

Each row is multiplied by (AG9). On $M_0,M_1$’s two branches, the right-endpoint is a convex function for $C$, and $x^2,x^2+R_0t$ is taken respectively. The first row is affine for $V_c$. The program multiplies $U$ by $1+w$ and clears the denominator, and then multiplies $1-a$ in the second and third rows.

<a name="s329"></a>

## 329. An extra generator in the eight-block case

<a name="s329-00"></a>

Now fix $L=8,\ g=1/2$, hence $B=7/16$. The goal is $Z_5<z_0=0.615$. If $t\ge1/2$, use (AG10). When $0.14\le t\le1/2$, use (AG8).

$$
E\le 1/2+B(C^2+2\eta x(1-C)-C/2)<z_0 .
$$

The right side is verified at both ends of $C=x^2,x^2+\eta t$. Assume $0\le t\le0.14$, and assume $E\ge z_0$. Let

$$
c=\max_{i\notin H}|c_i|\le 1/\sqrt2 .
$$

There must be $c^2>4tx$. Otherwise $E\le BJ_0+4tx(1-Bx^2)<z_0$. These two verifications are described in the small-far and flip groups of AG1. Therefore, the label corresponding to $c$ will not flip the original auxiliary bit.

<a name="s329-01"></a>

### $c\ge0.658$

The Pauli state reaching $c$ is combined with favorable signs into $H$. The new group remains commutative and its order doubles. After re-normalization, the new quantities are denoted as $B'=7/8$ and $x'=(1+c)/2-\tau$. Here, $\tau$ represents the probability of having the new signs but not belonging to the original principal block, and $0\le\tau\le t$ is the corresponding probability. Due to $x'\ge0.689$, it indeed corresponds to the probability of the new principal block. The small side mass of each original generated character is at most $1-(1+1/\sqrt2)/2$, and that of the new character is $R'=(1-c)/2$. Therefore, the small side mass of all generated characters does not exceed $R'$. Thus, the probability of non-main labels is at most $R'$, and the convolution with non-zero differences is at most $2x'R'$. The outer centered substructure has a mass of $u\le f'=1-c^2$, which can be proven using trace distance.

In (AG9), (AG12), new parameters are used, specifically:

$$
\begin{aligned}
 M'_0&=(1/B'-x')^2+(1-x')R',\qquad M'_1=2x'R',\\
 C'&\in[(x')^2,(x')^2+(1-x')R'],\qquad a'=(1-c^2)^2.
 \end{aligned}
$$

For $\tau\in[0,0.14],\ c\in[0.658,0.708]$, substitute $C'$ at both ends and $M'_0,M'_1$. The right-hand side of (AG12) is strictly less than $z_0$. See the extension group of AG1. The relaxed rectangle is used only for verifying polynomials, and $c\le1/\sqrt2$ is always used when selecting generating elements.

<a name="s330"></a>

## 330. A bound for small remaining expectations

<a name="s330-00"></a>

Still using the original group, $B=7/16$ and $t\le0.14$. For $0\le\lambda\le2$, subtract only $u^2(1-v)$ on the centralized subgroup from $E$. Using $u^2\ge2\lambda u-\lambda^2$ and $\langle1_{\mathcal C}uv\rangle\le\min(V_c,G)$, we obtain

$$
Z_5\le E-2\lambda x^2+\lambda^2/B+(2\lambda-\lambda^2)G . \tag{AG13}
$$

If $c\le c_+$, it is directly present

$$
E\le BJ_0+c_+^2(1-Bx^2),\qquad
 G\le B J_3+c_+(1-Bx^2),\qquad J_3=(1+(1-2t)^3)/2 . \tag{AG14}
$$

$H$ The average absolute cube value does not exceed $J_3$. Due to convexity, the mass outside $p_0$ is concentrated in a single label, which is similar to the fourth-order estimate of (AG8). The rough group verification of AG1 (AG14) after (AG13) is strictly less than $z_0$ in the following table.

| $c_+$ | $t$ Interval | $\lambda$ |
| --- | --- | --- |
| 0.605 | $[0,0.14]$ | 0.16 |
| 0.630 | $[0.025,0.14]$ | 0.10 |
| 0.650 | $[0.04,0.14]$ | 0.10 |
| 0.658 | $[0.05,0.14]$ | 0.10 |

To handle each small $t$ notch, remove $c_-\le c\le c_+$ from the table, and place $b=b_0+2t$, $u_0=4/7+t$.

| $c_-$ | $c_+$ | $b_0$ | $0\le t\le$ |
| --- | --- | --- | --- |
| 0.605 | 0.630 | 0.546 | 0.025 |
| 0.630 | 0.650 | 0.535 | 0.040 |
| 0.650 | 0.658 | 0.527 | 0.050 |

<a name="s330-01"></a>

### Anticommutation criterion

The non-chief conjugates satisfying $|c_i|>b$ do not flip, due to $b^2>4tx$. In different non-chief conjugates, these conjugates exchange oppositely pairwise. The second assertion is explained below.

Take $A$ as the representative of the absolute expectation $c$, and all representatives take favorable signs. For any high-expectation representative $J$ that commutes with $A$ and is not in the same orbit, both are independent logical Pauli operators within the principal block. The dimension of the principal block is $2D$, and the dimension of the joint original signal space within the principal block is $D/2$. Therefore, the probability of joint positive events is at most $D/(2r)+t=u_0$, while the union bound gives at least $(c+|c_J|)/2$. In the table, $b>2u_0-c_-$ excludes such an exchange.

Further suppose $J,K$ lie in two other distinct nonprincipal cosets and both anticommute with $A$ while commuting with each other. Put $S=(J+K)/2$ and $T=S^2=(I+JK)/2$. The operator $S$ is supported in $T$ and anticommutes with $A$, while $T$ commutes with $A$. Suppose $p=\operatorname{tr}(PT)/r$. In $T$, the unnormalized expectation of $A$ is at least $c+p-1$, and the expectation of $S$ is greater than $b$. For any unit direction combination $\cos\theta\,S+\sin\theta\,AT$ on $T$, the positive and negative eigenspaces in the main block are each $D/2$-dimensional. In fact, $JK$ is a non-scalar logical Pauli matrix. The rank of $T$ within the main block is $D$, and $S,AT$ is a pair of anticommutators that are anti-commutative. Therefore, the positive eigenprobabilities for any direction combination are at most $u_0$. This combination has only two eigenvalues, $\pm1$, on $T$, so the expectation does not exceed $p$ and $2u_0-p$ simultaneously. The maximum value for the direction is

$$
b^2+(c+p-1)_+^2<\min(p,2u_0-p)^2 .
$$

Move the second term to the right. The resulting upper bound increases at $p\le u_0$ and decreases at $p\ge u_0$, thus at $b^2<u_0^2-(c_-+u_0-1)^2$, which contradicts the table parameters. Here $c_-+u_0>1$, for the comparison of the two polynomials, see the anti group in AG1. Since every element of $H$ commutes with these representatives, changing the representatives within the same coset does not alter the commutation sign between the two cosets.

<a name="s330-02"></a>

### Moment bounds from anticommutation

For each nontrivial coset exceeding the threshold, its maximum squared expectation is denoted as $a_j$. By the anticommutation property, $\sum_j a_j\le1$, and $a_j\le c_+^2$. The excess of these cosets over the baseline $b^2$ is bounded using the convex function $y(y-b^2)_+$. Allocate unit mass greedily up to the cap $c_+^2$. At most two full terms contribute, due to $2c_+^2+b^2>1$. Therefore

$$
E\le BJ_0+b^2(1-Bx^2)+2B c_+^2(c_+^2-b^2). \tag{AG15}
$$

For the non-primary part of $G$, use $b$ multiplied by the corresponding $\pi$ masses as a baseline. A positive excess is required by $|c_i b_i|>b$. If two distinct cosets give positive excess, the sum of squared expectations in $\rho$ on the two anticommuting representatives is greater than $2b^2/c_+^2>1$, which is impossible. Thus at most one coset contributes positive excess. The part on $H$ with $G$ is at most $BC$, i.e.,

$$
G\le B(x^2+t^2)(1-b)+b+B c_+^2(c_+-b). \tag{AG16}
$$

The sharp group of $\lambda=0.16$ in [AG1] satisfies $z_0$ for all three rows, as verified by substituting [AG15]–[AG16] into [AG13]. This completes the entire estimation of the external region.

<a name="s338"></a>

## 338. Selecting a commuting group from products of expectations

<a name="s338-00"></a>

The following proofs (AH2)–(AH3). Let

$$
c_i=\operatorname{tr}(AW_i)/r,\qquad b_i=\operatorname{tr}(\rho W_i),
 \qquad \pi_i=(r/d)c_i^2 .
$$

Then $\sum_i\pi_i=\operatorname{tr}(A^2)/r\le1$, $G=\sum_i\pi_i c_i b_i$. Take the binary subspace $H$ generated by all labels satisfying $c_i b_i>1/2$. The squared expectations of two anticommuting Pauli operators in any state sum to at most one, which can be obtained from the square of any real linear combination. Use $A/r$ and $\rho$ each once, and then apply Cauchy–Schwarz to obtain that the sum of the expected products of two anti-commuting pairs is at most 1. Therefore, $H$ is exchanged.

$H$ is normalized to all $Z$ characters on the ancillary qubits. Let the distribution of the auxiliary labels during measurement $A/r$ be $p$, and the maximum probability be shifted to 0. Define

$$
g=D|H|/d,\quad B=sg,\quad x=p_0=1-t,\quad
 C=\sum_i p_i^2,\quad u_z=\sum_i p_i p_{i+z},\quad J=\sum_z u_z^2 .
$$

$g$ is an integer power of 2, with each block having a dimension of $d/|H|=r/B$, thus $Bx\le1$. The absolute expected value of the generated character is greater than $1/2$, so the probability of the less likely value among its two possibilities is less than $1/4$. Any two distinct labels can be separated by a certain generated character. Therefore, $p_i\le1/4$ holds for $i\ne0$, and this also holds when 0 itself is on the smaller side. Using the difference $z$ generated characters, pair each label in the small side with its translation, resulting in

$$
u_0=C,\qquad u_z\le x/2\quad(z\ne0),\qquad
 J\le C^2+\tfrac x2(1-C)\le\tfrac{x^2+x}{2}.
 \tag{AH8}
$$

The last step compares the two ends of $0\le C\le x$ using convexity. There is also $J\le C$, as well as $u_z\le C$ and $\sum_z u_z=1$.

Let $F(y)=y^2(y-1/2)_+$, $0\le y\le1$. These are increasing convex functions, and $F(y)\le y^4/2$. At $y\ge1/2$, the difference between them is $y^2(1-y)^2/2$. On $H$, $|c_i|$ is the absolute value of the character coefficient of $p$, hence $\mathbb E_H c_i^4=J$. Based on $1/2$ multiplied by the total mass, only the possible excess is considered on $H$.

$$
G\le\tfrac12+s g\,\mathbb E_H F(|c_i|),\qquad
 \frac{m-1/2}{s}=\tfrac12-\tfrac w2+w^3\ge\frac{10}{27}.
 \tag{AH9}
$$

The latter formula decreases in $0\le w\le1/3$. Due to $s\ge3/4$, it is sufficient to prove outside the main block.

$$
g\,\mathbb E_H F(|c_i|)\le \frac{10}{27}-\frac1{6912}
 \tag{AH10}
$$

Then $\delta\ge1/9216$ can be obtained.

<a name="s338-01"></a>

### Small clusters and main blocks

$g\le1/2$, at that time, the left endpoint is at most $1/4$. $g=1$ and $x\le1/2$, at that time, the left endpoint is at most $J/2\le1/4$. If $g=1,\ 1/2\le x\le23/25$, fix $p_0$, place all the tail masses on a single non-zero label. Since the original distribution is a convex combination of these distributions, and the absolute value of the $F$ composite character coefficients is a convex function, the original average does not exceed

$$
\tfrac14+\tfrac12 F(21/25)=0.369952 .
$$

This satisfies (AH10). The remaining $g=1,\ 0\le t\le2/25$ is assigned to [Section 340](proof.md#s340).

<a name="s338-02"></a>

### twice group

$g=2$, $p_0\le2/3$, and the other terms are at most $1/4$. On the polyhedra defined by these upper bounds, non-negativity, and a total sum of 1, the maximum value of a convex function can be found by examining only the vertices. Each vertex has at most one value between 0 and its upper bound. Otherwise, perturbations can be applied in both directions along the difference between these two values. Except for the four terms being all $1/4$, only three of them can be $2/3,1/4,1/12$. The former case has $J\le1/4$. The latter three distinct labels are affine independent. The absolute values of the characters are equally spaced, taking $1,1/2,1/3,5/6$. Thus, the left endpoint is at most $79/216$, satisfying (AH10).

<a name="s338-03"></a>

### Quaternium

$g=4$ at $x\le1/3$. When $x\le1/4$, (AH8) yields $J\le5/32$. The remaining $1/4\le x\le1/3$ fills the tail up to the upper limit of $1/4$.

$$
x^2\le C\le x^2+1/8+(1/2-x)^2\le19/72.
$$

For $z\ne0$, to distinguish its generating characters, 0 must be placed on the larger side. $1/4$ is used to define the probability on the larger side in pairs, but when the larger side is 0, $x$ is used, yielding $u_z\le1/8+2(x-1/4)p_z$. Thus

$$
J\le C^2+(1-C)/8+(x-1/4)x(1-x).
$$

$\sum_{z\ne0}p_z u_z\le (1-x)x/2$ is used here. Due to $C\ge1/16$, $C=19/72,\ x=1/3$ can be replaced by an upper bound, yielding $2J<0.361$, which satisfies (AH10).

<a name="s338-04"></a>

### more than sixteen times

If $g\ge16$, then $x\le1/(sg)\le1/12$. By (AH8), $gJ/2\le(1+x)/(4s)\le13/36$. Only $g=8$ remains.

<a name="s377"></a>

## 377. Selecting a coarse measurement

<a name="s377-00"></a>

The goal is to find $K\le H$ such that $|K|\le k/2$ and $S_K$ are sufficiently small. This ensures that each measurement block has at least $2p$ dimensions. Since the order of the groups is a power of two, there are three cases.

<a name="s377-01"></a>

### Small group

If $|H|\le k/2$, take $K=H$, then from (AL11) and (AL14), we obtain $S_K\le2f$.

<a name="s377-02"></a>

### Critical group

If $|H|=k$, the superscript $H$ is omitted for now. At this point, $a_x\le1$. Hence $C\le m+\theta^2=s-f$. In fact, if two coordinates are strictly between zero and one, transferring positive mass from the smaller to the larger until one reaches a boundary strictly increases the sum of squares. Set $Z=\max_{z\ne0} V_z$, $N=1-\mu_0$. For $i\notin H$, the balance of positive and negative characters on $H^\perp$ results in a total capacity of only $1/2$ for the positive part, and the mass of the negative part is at least $1/2-N$. Thus $h_i\le\min(1/2,2N)$. From (AL10), (AL14), we obtain

$$
T\le C-N(C-Z)+\min(1/2,2N)(s-C)
   \le\max\{C,\ s/2+(C+Z)/4\}.
 \tag{AL15}
$$

The piecewise linear function reaches its maximum at $N=0$ or $1/4$. The kernel of the non-zero character that reaches $Z$ is denoted as $K$. Pairing and merging yield $C_K=(C+Z)/2$.

If $S_K\le2f$, proceed to the next section. Otherwise (AL15), the second candidate value is strictly less than $s-f$, and only $N=0,\ C=s-f$ is feasible. At this point, $\nu$ is uniform on $H^\perp$, and $a$ contains $m$ full blocks and one partial block. Since both $B$ and $I-B$ are positive semidefinite, $B=I$ holds on full blocks and $B=0$ on empty blocks, with no off-diagonal terms with other blocks. Therefore, $B=Q+R$ and $Q$ are projections of all full blocks, $R$ is supported on some blocks, and $Q$ is preserved by all positive weights $W_j$. At this point, $T=s-f$ expands and using (AL9) yields (AL7). This has processed the exception cases.

<a name="s377-03"></a>

### Large groups

If $|H|\ge2k$, take

$$
G=\langle i:\ h_i>1/2,\ |b_i|>2f\rangle,\qquad
 w=\mu_0^G .
$$

For any $z\in\widehat H$ that is non-trivial on $G$, find the above generating element $i$ whose value is the negative of $z$. According to $i$, divide the measuring block $H$ into two halves. The sum of the smaller half is $(s-|b_i|)/2$. By translating $z$ and swapping these two halves, the mass of each partner is at most $1/g_H$, hence $V_z^H\le s-|b_i|<s-2f$. If $w\le1/2$, then at least half of the mass lies among those strictly less than $s-2f$, while the remaining mass is at most $C_H$. Moreover, $C_H\ge F_H\ge s-2f$. Thus $2\sum_z\mu_z^H V_z^H-C_H<s-2f$, which is a contradiction. Therefore, $w>1/2$. From (AL12), there is $g_G\le1$.

Outside $G$, each positive contribution satisfies $(2h_i-1)b_i^2\le4f^2 h_i^2$. Combining (AL10), (AL11), and (AL14) yields

$$
S_G+2\sum_z\mu_z^G D_z^G
 \le 2f+4f^2\Big(1-g_G\sum_z(\mu_z^G)^2\Big).
 \tag{AL16}
$$

If $g_G\le1/2$, take $K=G$, then $S_K\le2f+4f^2$. If $g_G=1/2$, it can also be reduced to $2f+7f^2/2$ using $w>1/2$ on the right-hand side.

If $g_G=1$, adjoin to $G$ a generating label outside it with $h_i>1/2$. The size of the new group is $2k$. The mass in the old zero fiber located in the new zero fiber is at most $1/2$, and the other part is at most $(1-h_i)/2<1/4$. Therefore, $1/2<w<3/4$. Take a non-zero character $z_*$ to minimize $\Delta=D_{z_*}^G$, and take its kernel $K$. Then $S_K=S_G+\Delta/2$, hence (AL16) implies

$$
S_K+2(3/4-w)\Delta
     +2\sum_{z\ne0}\mu_z^G(D_z^G-\Delta)
 \le 2f+4f^2(1-w^2).
 \tag{AL17}
$$

Especially $S_K\le2f+3f^2$. Thus, except for the proven exceptions, all required subgroups have been selected.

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

<a name="s279"></a>

## 279. Two explicit overlap estimates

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

<a name="s288"></a>

## 288. The group generated by large expectations

<a name="s288-00"></a>

Let $H$ be the group generated by all labels whose expected modulus strictly exceeds $1/\sqrt2$, ignoring phase. They commute pairwise, as the square sum of the inverse-commuting two Pauli expectations does not exceed 1. $H$ is not expanded into a maximal commuting group for now. Write

$$
g=|H|/G,\quad h=2^{1-m/2},\quad
 p=(p_x)_{x\in H^*},\quad p_0=1-t=\max p_x,\quad c_2=\sum_x p_x^2 .
$$

Here, $p$ is the probability of joint eigen measurements, which has been shifted to 0 at the maximum point. Its character transformation is denoted as $\widehat p$, and $J_k=\mathbb E_{\gamma\in H}|\widehat p(\gamma)|^k$. The contribution of $F$ within the group is $gJ_m$. Due to $J_2=c_2$, $m$ outside the group is at most $h$ times the square.

$$
F\le gJ_m+h(1-gc_2)\le h+(1-h)gJ_m . \tag{AD2}
$$

When $g\ge f$, let $F_0=f/g$, $\tau=(1-F_0)\beta$. The proof in [Section 276](proof.md#s276) provides an affine space $A$ of any dimension $i\le\log_2(g/f)$ on $H^*$.

$$
p(A)\le1-(1-2^i F_0)\beta .
$$

Indeed, the relative size of the corresponding subgroup is $g2^{-i}$, and the length of the original spectrum block is $Dg2^{-i}$. Thus, $t\ge\tau$, and as stated in [Section 277](proof.md#s277)

$$
J_m\le F_0+(1-F_0)y^m
 -\mathbf 1_{\{t\le1/2\}}(t-\tau)S_m(t,y),\quad
 S_m(t,y)=\sum_{i=0}^{m-1}(1-2t)^iy^{m-1-i}. \tag{AD3}
$$

If $g=f$, then only the trivial bound $J_m\le1$ is used. In the following sections, for the case of (AD3) with loss, $g>f$ is applicable.

Any two distinct measurement labels are separated by at least one large expected generating element. At this character, the total mass of the smaller side is less than $(1-1/\sqrt2)/2<147/1000$. This gives the second largest probability $p_{(2)}$ a spectrum-independent bound. By using two points to form an affine line, we have

$$
p_{(2)}\le\min(0.147,\ t-(1-2F_0)\beta)\qquad(g\ge2f). \tag{AD4}
$$

When there is no second point, it is set to zero. All finite decimals below represent exact rational numbers.

<a name="s289"></a>

## 289. Mass inside and outside a centralizer

<a name="s289-00"></a>

Let $H^\perp$ be the set of Pauli labels that commute with $H$. Its normalized expectation square sum is exactly $c_2$. This represents the purity of the original pure state density matrix after conjugate averaging according to $H$, since the non-zero eigenvalues of the joint eigenspace are $p_x$. Therefore, the square masses outside $H^\perp\setminus H$ and $H^\perp$ are respectively $(1-g)c_2$ and $1-c_2$.

Let $t\le1/2$ and take $p_{(2)}\le r\le0.147$. For a Pauli outside $H^\perp$ the signs of commutation with $H$ are specified by a nonzero $u\in H^*$. Averaging $\widehat p$ over the characters that anticommute with it gives $p_0-p_u$. Indeed the character average is 1 at zero and $-1$ at $u$, and vanishes elsewhere. Therefore, the expectation modulus of at least one anticommutation partner reaches $1-t-r$. By the anticommutation boundary and the group external threshold value

$$
s=\min\{1/2,1-(1-t-r)^2\}^{m/2-1},\qquad
 F\le gJ_m+h(1-g)c_2+s(1-c_2). \tag{AD5}
$$

In the above formula, the additional tags within the centered substructure are still denoted by $h$.

Control uniformly the non-zero values of $p*p$. For $u\ne0$, let $x=1-t$ and $z=p_u$. After removing 0 and $u$,

$$
(p*p)_u\le2xz+r(1-x-z)\le r(1+x-r)=:A .
$$

Here $x\ge r$. Convolution involves binary addition without a averaging factor. $J_{2j}$ equals the probability of independently taking $2j$ XORs to zero, hence

$$
J_{2j}\le W_j(c_2),\quad W_1(c)=c,\qquad
 W_{j+1}(c)=A+(c-A)W_j(c) \quad (c\ge A). \tag{AD6}
$$

In fact $(p*p)_0=c_2$, the remaining points are at most $A$. On $c\ge A$, each $W_j$ is non-negative, increasing, and convex. This can also be seen from the non-negative polynomial coefficients in $c-A$.

If $t\ge1/2$, then there is $c_2\le0.324$. When $p_0\ge0.147$, use $c_2\le p_0^2+0.147(1-p_0)$. Otherwise, directly use $c_2\le p_0$. Similarly, the non-zero convolution terms do not exceed $1/5$. At $g=1$, $c_2\le1/5$ can be directly used as (AD2), while the rest use $J_m\le J_4\le c_2^2+(1-c_2)/5$. The corresponding convex upper bound is taken as the maximum at both ends of $1/5,0.324$. $g\le1/2$ at $gJ_m\le0.162$, also controlled by (AD2).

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

<a name="s320"></a>

## 320. Finite certificates and a second implementation

<a name="s320-01"></a>

### Continuous parameters

Appendix AF1 is expanded directly using rational coefficients. For $K$ in the (AF5) chain, the positive denominators are first removed. For the two differences in (AF15) and the deficit in (AF18), the common factor $t$ is first removed from the polynomial ring. For the monomial $t^i$ on the interval $[a,b]$, the coefficient indexed by $j$ in the Bernstein basis of degree $n\ge i$ is

$$
\sum_{k=0}^{\min(i,j)}
 \frac{\binom{i}{k}\binom{j}{k}}{\binom{n}{k}}a^{i-k}(b-a)^k .
$$

Two variables are tensor multiplied. The basis functions are non-negative on the interval and their sum is 1, so the minimum coefficient is a strict lower bound or an attainable lower bound. The program computes 528 coefficients for 66 polynomials, all of which are strictly positive. For each class, the output consists of the number of polynomials, the number of coefficients, and the floor value of the minimum coefficient multiplied by $10^{12}$. $w=0$ is used only for closed intervals, while the actual spectrum includes $w>0$.

<a name="s320-02"></a>

### Finite groups

AF2 uses integer heights and integer comparisons to verify the six rows of [Section 317](proof.md#s317), and enumerates the affine rank, zero set, and union of the [Sections 318](proof.md#s318)–319. The auxiliary labels only need to be enumerated in three positions. The maps containing zero points are determined by the kernel of the three-dimensional domain. When the zero set is non-empty and does not include the origin, it is a non-zero coset of the kernel, while the empty set case is achieved by non-zero constant mappings. No additional ancillary qubits are added to the labeling. The worst rational upper bound in the table of [Section 317](proof.md#s317) is $5327844181/9600000000$.

<a name="s320-03"></a>

### Another route of computation

Cross-computation program: Solves linear equations from rational interior point function values, using $t$ up to 6 times and $w$ up to 10 times Bernstein bases. The constant interval uses a one-dimensional constant basis. A total of 960 strictly positive coefficients are obtained from the same set of comparisons. Also, using the threefold and complex sums of Walsh transform, six rearrangements bounds are computed. And using two methods—affine mapping enumeration and translation product Walsh fourfold sums—the fractions in Table 311 are calculated.

To test the transposition symbol, take $\zeta=(1,1+i,2-i,1-2i)^{\mathsf T}$ and $P=I_4-\zeta\zeta^\dagger/13$ additionally. The eight-point tensor is directly contracted with Gaussian integers, with the point placed at $13P$ or its conjugate. The defect is represented by the identity matrix. Among the 37 configurations with zero, one, or two defects, the defect value for no defect is $26401332429$, and all eight single defect values are $2394209277$. The twelve coplanar double defect values are all $229942125$, and the sixteen noncoplanar double defect values are all $230129133$. The two types of six-point values are indeed different. These are the regression tests for (AF6)–(AF7), which demonstrate that the symbolic argument in [Section 313](proof.md#s313) is still required for general complex projections.

The program only verifies a limited set of steps listed. The main theorem also relies on the analytical derivations in [Sections 312](proof.md#s312)–319 and 321, as well as the proof of related part theorem 33.1 at flat endpoints. The two programs implement the same mathematical reduction and therefore share its hypotheses.

<a name="s334"></a>

## 334. Two finite checks and the limiting spacing condition

<a name="s334-01"></a>

### Polynomials

Appendix AG1 expands all comparisons into rational numbers. First, multiply by the known positive denominator. If necessary, cancel the zero factors at the endpoints in the polynomial ring. Then express each polynomial on the rectangle as a Bernstein basis. The $t^i$ on the interval $[a,b]$ has the coefficient indexed by $j$ in the basis of degree $n\ge i$.

$$
\sum_{l=0}^{\min(i,j)}
 \frac{\binom il\binom jl}{\binom nl}\,a^{i-l}(b-a)^l .
$$

Two variables use the transformation respectively. The basis functions are non-negative and their sum is 1. The positive coefficients provide the positive lower bounds on the entire closed rectangle. AG1 outputs the integer obtained by rounding down the product of the number of rectangles, the number of coefficients, and the minimum coefficient $10^{12}$. There are 108 polynomial intervals or rectangles in total, and all 2,853 coefficients are strictly positive. [Section 329](proof.md#s329): The two variables for the extended rectangle are $\tau,c$. The variable in [Section 333](proof.md#s333) is $a,w$. Do not misinterpret the letter used for program reuse as the original $t$.

<a name="s334-02"></a>

### Finite geometry

AG2 first verifies by a standard numbering (AG18), and then applies the method described in [Section 332](proof.md#s332) to assign two sets of auxiliary labels, resulting in the full-coefficient table for (AG19). The three rows in the output correspond sequentially to $00,01,11$, arranged item by item starting from the 0th power. The constant 1 in the first row indicates a zero-marking, which is also estimated using the main block formula.

<a name="s334-03"></a>

### Another Implementation

The cross-computation program uses only the Python standard library and does not read AG1 or AG2. It takes a per-bit or closure on scalar affine function pairs consistent at all empty points, directly generating auxiliary markers of unlimited dimension, and processes intervals in dictionary order. The following table presents the merged previous marker pairs. It does not rely on [Section 332](proof.md#s332) regarding the enumeration of constant vectors and three-dimensional images. Both paths yield the same (AG19) coefficient table.

| $k$ | $00$ | $01$ | $11$ |
| --- | --- | --- | --- |
| 3 | 5 | 11 | 25 |
| 5 | 53 | 121 | 267 |
| 6 | 145 | 323 | 697 |
| 7 | 256 | 576 | 1296 |

The check also verifies (AG18) for all 1,248 hitting sets across the possible positions of the empty point. Solve the interpolation equations using the regenerated tables and rational interior samples of the bounds. Use degree 12 in the first variable, degree 10 in the second, and degree zero for a fixed parameter. All 11,802 coefficients are positive. The smallest is $11/68600$.

<a name="s334-04"></a>

### Check the recursive sequence

In dimensions 8, 16, 32 and 64 use threshold sets $\{1,7,8\}$, $\{1,2,14,16\}$, $\{3,28,32\}$ and $\{1,7,56,64\}$, respectively. Choose the threshold independently at each of the eight positions. Enumerate the 16 scalar affine functions for the most significant bit, count admissible maps recursively and compare term by term with [Section 325](proof.md#s325). The four groups contain 6,561, 65,536, and 6,561, 65,536 items respectively, totaling 144,194 items, all of which are consistent. This part verifies the counting identities for the sorted state. The comparison of any complex projection also requires the operator derivations in the main text.

<a name="s334-05"></a>

### A specific boundary

If rank 2 is allowed before $r=7$, the spacing condition for $q=1$ becomes invalid. Numbered by vertex $0,\ldots,7$, the count of the threshold $(2,2,7,7,7,7,7,7)$ is 142, and it increases to 172 after scaling up to $(2,2,7,8,7,8,7,8)$. When the two small rank labels are the same, each contributes 43. When they are different, the translation difference is 1, forcing the other three pairs of representatives to avoid 6 and 7, with each contributing only 28, hence $2\cdot43+2\cdot28=142$. This indicates that the lossless amplification in [Section 325](proof.md#s325) cannot exceed this boundary. For the positive spectrum where the drops are exactly at $2,7,8$, the five intermediate amplitudes are equal, and Theorem 25.1 in [Section 201](proof.md#s201) of the study covers it by another method. The counter-example here applies only to the counting step.

<a name="s340"></a>

## 340. A local estimate on the principal block

<a name="s340-00"></a>

Just consider $g=1,\ 0\le t\le2/25$. Let $\Pi$ be the projection of the auxiliary label 0, with dimension $D$. First take $\rho=|\psi\rangle\langle\psi|$, write $\alpha=\|\Pi\psi\|,\ \beta=\|(I-\Pi)\psi\|$, and set $a=\sqrt t$. We prove

$$
G\le
 \alpha^2[m-(3-3w)t+7t^2]
 +2\alpha\beta(4a^3+7a^4)
 +\beta^2(3t+22t^2).
 \tag{AH15}
$$

<a name="s340-01"></a>

### Terms entirely in the principal block

The trace of the principal compression $X=\Pi A\Pi|_\Pi$ is $r(1-t)$. By expanding with (AH7) and replacing the trace of the complement operator with $q+rt$, the principal term is at most

$$
\alpha^2\big[(1+w)^2-3(1+w)(w+t)+3(w+t)^2\big]
 =\alpha^2[m-(3-3w)t+3t^2].
$$

<a name="s340-02"></a>

### Other items

According to (AH6), the four auxiliary labels on both sides differ by a common translation. For each label, only zero or non-zero values are recorded, denoted as 0 or 1 respectively. Taking $E_0=\Pi,\ E_1=I-\Pi$ as an example, each position corresponds to $E_i A E_j$ or $E_i\rho E_j$. The position where $\rho$ is located is called position 0, and the other three are $1,2,3$. Let the set of positions in the next three rows and columns where the marking is 1 be denoted as $S,T$.

Pick any two binary subsets $I,J$ from $\{1,2,3\}$. Duplicates are allowed. After removing the norm of the two components at $r^2$ and position 0, the absolute value is at most $a^N$, where

$$
N=|(I\mathbin{\triangle}J)\cap(S\cup T)|
       +|I\cap J\cap S|+|I\cap J\cap T|.
 \tag{AH16}
$$

Write each of the four factors as a product of two contractions, and combine them into a left-right tensor $B,C'$. From $\mathcal R\ge0$,

$$
|\operatorname{tr}(\mathcal R B C')|^2
 \le\operatorname{tr}(\mathcal R BB^\dagger)\,
      \operatorname{tr}(\mathcal R (C')^\dagger C').
$$

At position 0, after removing the norm, it is a rank-1 operator consisting of two unit vectors. It can be divided into two Hilbert–Schmidt factors with norm 1 using any intermediate unit vector. If a component is zero, the corresponding term is inherently zero. For other positions, the entire term is placed on the left only when $I$, and on the right only when $J$. If neither option is chosen, it can be assigned arbitrarily. When selecting both, use $E_i\sqrt A$ and $\sqrt A E_j$. One cell on each side is not selected. The corresponding positive contraction is enlarged to an identity matrix, and the remaining three cells can take the product of traces. For a single-cell selection, as long as one row or column is 1, the square of its Hilbert–Schmidt norm is at most $\operatorname{tr}(E_1 A)=rt$, because $A^2\le A$. For double-cell selection, $rt$ or $r$ are used according to the respective markers. This proves (AH16), and indicates that $A$ idempotence is not required.

Each marker takes the maximum value $N$. The columns in the table below represent the number of items for each exponent, and the first two characters in each row indicate the marker for the row and column at position 0.

| Position 0 | $N=0$ | $N=1$ | $N=2$ | $N=3$ | $N=4$ |
| --- | --- | --- | --- | --- | --- |
| 00 | 1 | 0 | 0 | 0 | 4 |
| 01 | 0 | 0 | 0 | 4 | 7 |
| 11 | 0 | 0 | 3 | 0 | 22 |

The table follows by direct counting. If the common translation is zero, both sides are identical, and exactly one 1 cannot appear in a row. The rest can be any value. If the translation is non-zero, each position can only be $01,10,11$, and neither side can have exactly one 1. To avoid relying on whether these necessary conditions are sufficient, Appendix AH directly generates the table using three free row labels and all possible values of the translation. The span of four vectors is at most four-dimensional, so no items will be omitted. Row $10$ is identical to row $01$. Replace the unique constant term in row $00$ with the principal block estimate to obtain (AH15).

<a name="s340-03"></a>

### Quantitative margin

Subtract the quadratic form of (AH15) from $m$. Due to $3-3w\ge2,\ m\ge7/9$, the two diagonal elements are at least $(2-7t)t$ and $7/9-3t-22t^2$, respectively. After further subtracting $t/2$ and $1/8$ respectively, the resulting matrix remains semidefinite. Specifically, at $t\le2/25$, the first diagonal element is at least $0.94t$, the second diagonal element is greater than $0.27$, and the square of the off-diagonal element is

$$
t^3(4+7\sqrt t)^2\le36t^3\le0.2304t<0.94\cdot0.27t
$$

It holds for $t>0$, and holds directly for $t=0$. Therefore

$$
\delta\ge \tfrac12t\alpha^2+\tfrac18\beta^2.
 \tag{AH17}
$$

Here, the mixture $\rho$ also holds, and $\alpha^2=\operatorname{tr}(\Pi\rho),\ \beta^2=1-\alpha^2$ suffices. The reason is that the average is taken over the same selected block for the pure state decomposition, and the local proof does not choose a different commuting group for the pure components.

If $\delta<1/9216$, [Sections 338](proof.md#s338)–339 exclude all external cases, (AH17) also provides $\delta\ge t/2$ and $\delta\ge\beta^2/8$. If $\delta=0$, the positivity forces $A,\rho$ to all support on the main block, (AH7) yields (AH4). The construction of the reverse and boundary cases is given in [Section 337](proof.md#s337), and Theorem 36.1 is proved.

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

<a name="s318"></a>

## 318. The seven-point error outside the principal block

<a name="s318-00"></a>

According to (AF7) and [Section 316](proof.md#s316) and Section 317, it is sufficient to prove $W\le W_*$ under $g=1,\ 0\le t\le1/25$. Using the Clifford coordinates from [Section 314](proof.md#s314), the dimension of the principal block is $D$, and the principal block is compressed to $X$, $\operatorname{tr}X=rx$, and $0\le X\le I_D$. The defect is placed at vertex 0. Let $\mathcal W_D(X)$ be the unnormalized cube values of seven $X^{[v]}$ and one identity matrix in $D$ dimensions. Prove below.

$$
W\le \frac{\mathcal W_D(X)}{r^4}
 +\frac{21t^2+105t^3+129t^{7/2}}{\sqrt{s}}
 +(7t^{3/2}+29t^2)^2 . \tag{AF17}
$$

On the two sets of affine labels—rows and columns—only the affine mapping of auxiliary vectors is considered. Since vertex 0 corresponds to the identity matrix, the two mappings take the same value there. A set of vertices is defined such that one mapping takes non-zero auxiliary values at the remaining seven points. Specifically, by applying the auxiliary null projection $\Pi_0$ or $\Pi_1=I-\Pi_0$ to each point, the vector corresponding to the specified label can be extracted from $|\mathcal A_d\rangle$, without the need to enumerate all actual auxiliary values individually.

<a name="s318-01"></a>

### The defect value is zero

Here each pair of mappings is a linear mapping, and the markers represent the complement of the kernel. Except for the empty marker, there may be 7 markers of size 4, 7 markers of size 6, and 1 marker of size 7. When ancillary qubits are insufficient, the number can be even smaller. The two pairs of markers are ordered and paired. The non-empty union contains at most $21,105,129$ pairs according to the size $4,6,7$, which represents the intersection of the two kernels, and can also be enumerated using AF2. Both pairs being empty results in $\mathcal W_D(X)$. The remaining pairs use (AF3). The factor at the defect is $\Pi_0$, and the norm is $\sqrt D$. The factor at other positions is $\Pi_i P^{[v]}\Pi_j$, and the norm is at most $\sqrt r$. As long as one side has a non-zero auxiliary label, it is at most $\sqrt{rt}$. Since $P$ is a projection and $\operatorname{tr}(\Pi_1 P)=rt$. Therefore, the union size of $k$ divided by $r^4$ is at most $t^{k/2}/\sqrt{s}$.

<a name="s318-02"></a>

### Nonzero at the missing point

The zero set of the mapping is an empty or non-zero affine subspace. Among the seven retained points, 7 markers of size 3 have an affine rank of 3, while the remaining 29 markers have an affine rank of 4. The latter is divided into 21 markers of size 5, 7 markers of size 6, and 1 marker of size 7. Here, the affine rank is the linear rank of the augmented vector $(1,v)$. For each marker, the diagonal terms with the same row and column are first estimated. Select as many affine-independent marker points as possible, and then only among the seven retained points complete a set of information sets. The diagonal terms are positive semidefinite contractions, and the trace of the selected marker positions is $rt$. The trace of the additional markers is at most $r$. According to the upper bound on the product of the information set traces, after normalization, both types of diagonal terms are at most $t^3,t^4$. The original tensor operator is positive semidefinite, hence the absolute values of the matrix elements between different markers are at most the geometric mean of the two diagonal terms. By summing the square roots of each diagonal term and then squaring the result, the last term of (AF17) is obtained exactly. This approach avoids assigning a dimension factor to each non-zero auxiliary label at the defective positions individually.

<a name="s337"></a>

## 337. Positivity on planes and complementary operators

<a name="s337-00"></a>

Let $\mathcal R=d^{-1}\sum_i W_i^{\otimes4}$. The phase of Pauli multiplication is a fourth root, and the fourfold tensor product eliminates the phase. Therefore, $\mathcal R/d$ is the average of a finite group representation, that is, an orthogonal projection.

$$
\Phi_d(L_0,L_1,L_2,L_3)=\operatorname{tr}\left(\mathcal R\bigotimes_j L_j\right)
$$

The trace against this positive operator is nonnegative for positive semidefinite inputs. Multilinearity therefore gives monotonicity in the positive semidefinite order in each input separately. When any input is an identity matrix, only the identity Pauli matrix remains, and the result equals the product of the other three traces. In particular $K_d(A)\ge0$.

The subscript for $|x\rangle$ is a binary vector. Sum the $X$ type flip and $Z$ type characters respectively.

$$
\Phi_d(L_0,L_1,L_2,L_3)=
 \sum_{x_0+x_1+x_2+x_3=0}\ \sum_{h\in\mathbb F_2^n}
 \prod_{j=0}^3 (L_j)_{x_j,x_j+h}.
 \tag{AH6}
$$

Here, all additions are XOR operations. The four-tensor arrangement eliminates the additional phase of $Y$. If the three inputs all reside in the same standard $D$-dimensional code, i.e., within a subspace where the ancillary qubits are all zero, then the rows and columns in the fourth position also belong to this code. Therefore, calculations can be performed in $D$ dimensions, and only its compression is required. Generally, the stabilizer code can be transformed using Clifford operations first. Commuting Paulis may be sent simultaneously to $Z$ characters on ancillary qubits. Use single-qubit Clifford and controlled-NOT gates to reduce a nontrivial generator to a single $Z$. Clear that bit from the other commuting generators by multiplication and proceed inductively on the remaining bits. Flips by $X$ select the joint eigenlabel.

In the $D$-dimensional code, if $Q=I_D-A$, then by the cubic expansion

$$
K_D(A)=(D^2-3Dq+3q^2)I_D-K_D(Q)
       =r^2m I_D-K_D(Q).
 \tag{AH7}
$$

Therefore, once it is proven that the equality requires a common support code, (AH4) is the necessary and sufficient condition.

Fill $\lfloor r\rfloor$ positions with 1s along the diagonal of $A$ from left to right. If the remainder is non-zero, fill that remainder. Otherwise, keep it as 0. Take $\rho=|0\rangle\langle0|$. All non-zero coordinates in $Q$ within the code are located in the latter half. The XOR of these three labels is also in the latter half, hence (AH6) yields $\Phi_D(\rho,Q,Q,Q)=0$. Thus, the right endpoint of (AH5) is reached. For $D=1$ and $3/4\le r<1$ that are outside the scope of the theorem, the input norm constraint is automatically satisfied, with a maximum value of 1, achieved by stabilizer pure states.

<a name="s339"></a>

## 339. Affine independence and a convolution deficit

<a name="s339-00"></a>

Now $x\le1/6$. Multiply all probabilities by 24, and denote as

$$
v_i=24p_i,\qquad U_z=\sum_i v_i v_{i+z},\qquad c=U_0,\qquad
 \mathcal D=\sum_{z\ne0}U_z(48-U_z).
$$

Thus $\sum_i v_i=24$, each value does not exceed 4, and the small side mass of the generated characters is less than 6. By (AH8), there is $U_z\le48$ for $z\ne0$. We prove

$$
\mathcal D\ \ge\ R(c)+12,\qquad R(c)=c^2-48c-3072 .
 \tag{AH11}
$$

In fact, $24^4J=c^2+48(576-c)-\mathcal D$. Therefore, (AH11) leads to $24^4J\le30720-12$, and further to $4J\le10/27-1/6912$, which is sufficient for (AH10).

When $c\le84$, the convex function $R$ is at most $-48$ on $[0,84]$, the conclusion holds immediately. Assume $c>84$. The label of $v_i>3$ is called the major label, the set is $T$, and the number is $l$. Write

$$
e=\sum_{i\in T}(v_i-3),\quad L=24-3l-e,\quad
 A_*=\sum_{j\notin T}v_j(3-v_j).
$$

Then $0\le A_*=72+\sum_{i\in T}v_i(v_i-3)-c\le72+4e-c$. Hence $e>3$. From $e\le l$ and $3l+e\le24$, only $l=4,5,6$ is possible.

<a name="s339-01"></a>

### Geometric facts

Any small side of a generating character can accommodate at most one large label. If the XOR of a set of non-empty even distinct large labels is zero, then each small side of the generating character intersects this set in an even number of labels, and thus none at all. Such characters cannot distinguish any two points within the group, leading to a contradiction. Therefore, the large labels are affine independent. The differences given by unordered large label pairs are distinct. The XORs given by unordered large label triples are also distinct, and each such XOR lies outside $T$.

Write

$$
H_3=\sum_{\{i,j,k\}\subseteq T} v_{i+j+k}.
$$

Therefore $H_3\le L$. The difference between each major tag is $U_{i+j}\ge 2v_iv_j\ge18$, so

$$
\mathcal D\ge18\left(48\binom l2-\sum_{\{i,j\}\subseteq T}U_{i+j}\right).
 \tag{AH12}
$$

<a name="s339-02"></a>

### Five or six large labels

Classified according to the number of major labels in each of the two factors. For items with two major labels, the maximum is $32\binom l2$. When there is exactly one major label, for three distinct major labels $i,j,k$, the subscript of the other factor is $i+j+k$. Each triple has three ways to specify the difference, two orders of the factors, and the major factor is at most 4, thus the total is at most $24H_3$. Ordered pairs without major labels appear at most once, and no identical labels are present, hence

$$
\sum_{\{i,j\}\subseteq T} U_{i+j}\le
 32\binom l2+24L+L^2-\sum_{j\notin T}v_j^2 .
 \tag{AH13}
$$

If $l=6$, then $L\le3$, hence $\mathcal D\ge18(240-72-9)=2862$. And $c\le96$, hence $R(c)\le1536$.

If $l=5$, on $[3,4]$ $v^2\le9+7(v-3)$, thus $\sum_{j\notin T}v_j^2\ge c-45-7e$. Let $b=(c-72)/4$, and there is $3<b\le e\le5$. From (AH12)–(AH13) we obtain

$$
\mathcal D-R(c)\ge
 18[160-24(9-e)-(9-e)^2+c-45-7e]-R(c).
$$

After fixing $c$, the right-hand side increases with $e$, and can be replaced by $b$. Substituting $c=72+4b$ further yields a concave quadratic function related to $b$. It has values of 12 and 104 at both ends 3 and 5, hence (AH11) holds.

<a name="s339-03"></a>

### Four large labels

At this point, $c\le86$. This is because, under a total of 24, the upper limit for four positions is 4, while the others have an upper limit of 3. The square sum is maximized by $4,4,4,4,3,3,2$.

Take any large label triple $i,j,k$, and let $u=i+j+k$. The generated character must distinguish these three labels. At least two different large labels must fall separately into the small side of a generated character, otherwise the other two cannot be distinguished. In these two measurements, $u$ is in the small side, as exactly one of the three labels is in the small side. Therefore, $v_u$ is at most 6 minus the second-largest weight of these three. The large weight is at least $3+(e-2)/2$, since when the four increments $v-3$ are arranged in a non-increasing order, the first two are at most 1, and the sum of the remaining two is at least $e-2$. Different triples yield different $u$, therefore

$$
\frac{e-2}{2}H_3\le A_*\le72+4e-c,\qquad H_3\le88-c .
 \tag{AH14}
$$

The final form uses $2(72+4e-c)/(e-2)$, which increases with $e$ at $c>84$, $e\le4$.

Take the generating characters of $i,j$ and swap their names to make $i$ on the smaller side. Pair each item on the smaller side with the corresponding item on the larger side, whose difference is $i+j$. All items on the smaller side except $i$ are non-large labels, and their total mass is at most $6-v_i$. Estimate the other end of the pair at 3 first. If it is another large label $k$, then add the difference.

$$
U_{i+j}\le 2v_i v_j+6(6-v_i)
      +2\sum_{k\in T\setminus\{i,j\}}(v_k-3)v_{i+j+k}
 \le44+2\sum_{k\in T\setminus\{i,j\}}v_{i+j+k}.
$$

After summing six pairs, the last term equals $6H_3$. From (AH12), (AH14),

$$
\mathcal D\ge18(24-6H_3)\ge108(c-84).
$$

$108(c-84)-R(c)$ is a concave quadratic function, and the value of $84,86$ is $48,20$. This proves (AH11). Thus, all the external conditions of (AH10) are established.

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