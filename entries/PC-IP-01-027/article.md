# Exterior powers at Schmidt rank eight

Yang-Guang Yang

## Question

Which frame conditions or amplitude restrictions imply the sorted-basis bound at rank eight?

## Result and approach

In eight dimensions the middle exterior power is self-dual in a way that affects estimates involving four-column minors. A bound derived by treating those minors as independent can fail. The determinant contribution and the conjugation convention must be retained.
The proofs compare squared Pauli traces on exterior powers and keep a separate account of the triple marginals. The resulting estimates apply to specific frames or spectra. An arbitrary embedding can alter the compression and must satisfy the hypotheses used at each step. For a product of two dimension-eight codes the sufficient leakage threshold improves to the least positive squared amplitude divided by fifteen. A plane calculation gives a rank-eight leakage test independent of the last three weights. The sharp leakage envelope holds at all real orders above one.

## Scope and attribution

Support conditions and the size of each register are part of the statements. A calculation on three qubits per side does not cover arbitrary extensions.

## Leakage from a stabilizer code

For a vector $x$ on a register of dimension $d$ and an integer $k\ge2$, define $F_k(x)=d^{-1}\sum_P|\langle x,Px\rangle|^{2k}$ for the Hermitian tensor Paulis without normalizing $x$. Let $\Pi$ project onto a stabilizer code, $\|\psi\|=1$, $x=\Pi\psi$, $y=\psi-x$, and $\delta=\|y\|^2$. Then

$$
F_k(\psi)\le F_k(x)+
\sum_{j=2}^{2k}\binom{2k}j(1-\delta)^{2k-j}\delta^j
 +(4\delta)^{k-1}(2\delta-\delta^2).
$$

In particular the error at order two is at most $(14-12\delta+3\delta^2)\delta^2$.

**Proof.** Write $a_P=\langle x,Px\rangle$ and $b_P=\langle y,Py\rangle$. A Pauli commuting with every code generator preserves the code and its orthogonal complement, giving expectation $a_P+b_P$. All other Paulis have $a_P=0$. The linear term in the even-power expansion over commuting Paulis vanishes. Choose signs of the stabilizers so they fix the code. Average a commuting Pauli over its coset under the stabilizer group. A change of representative by a sign cancels in $a_P^{2k-1}b_P$. The first expectation is unchanged before that sign adjustment, and averaging the second inserts $\Pi$ on $y$, giving zero. For higher terms use $|a_P|\le1-\delta$, $|b_P|\le\delta$ and $d^{-1}\sum_P b_P^2=\delta^2$ by orthogonality.

For remaining Paulis the expectation on the normalized code component vanishes. Its modulus on $\psi$ is at most $2\sqrt\delta$ by the trace norm of the difference of the pure states. This follows by diagonalizing on their span. The case $\delta=1$ is trivial. The normalized sum of squares over these Paulis is at most the squared Hilbert–Schmidt norm of $|\psi\rangle\langle\psi|-|x\rangle\langle x|$, namely $2\delta-\delta^2$. Multiplying yields the final term. Expansion at $k=2$ gives the polynomial above.

### The sharp loss at order two for a majority code component

For $0\le\delta\le1/2$ the best upper bound depending only on the leakage is
$$
F_2(\psi)-F_2(x)\le 14(1-\delta)^2\delta^2+\delta^4.
$$
For a proper nonzero code every such value is attained. A quantitative correction also records how widely the leakage is distributed.

**Syndromes.** Use a Clifford change of coordinates so that the code consists of the states with a fixed zero string on the first $s$ qubits. To see this normal form, rotate the nonidentity factors of a generator to $Z$ and use controlled additions and swaps to reduce that string to one $Z$. Correct its sign by $X$. Since the other generators commute with it, multiplying by this generator when necessary clears the first position. Iterate on the remaining qubits. These transformations preserve the moment by permuting signed Paulis.

Write $\psi=\sum_z |z\rangle\otimes v_z$ in these coordinates, with $z$ in the binary vector space of length $s$. Set $h_z=\|v_z\|$, $A=h_0^2=1-\delta$, $w_z=h_z^2$ for $z\ne0$. Define
$$
D=\sum_{a,b\ne0,\ a\ne b}w_aw_b,\qquad
T=\sum_{a,b\ne0,\ a\ne b}w_aw_bw_{a+b}.
$$
All index sums count ordered tuples and addition of labels is binary. We prove the stronger bound
$$
F_2(\psi)-F_2(x)\le14A^2\delta^2+\delta^4-\frac{14}{3}A^2D.
$$

**Cube expansion.** For a fixed syndrome shift $a$ and a Pauli $P$ on the remaining register of dimension $l$, the relevant expectations, up to phases, are
$$
\sum_z(-1)^{b\cdot z}\langle v_{z+a},Pv_z\rangle .
$$
Expand absolute fourth powers and average over $b$. The four labels have XOR zero, so in their specified order they are $z,z+c,z+e,z+c+e$ for a unique triple $z,c,e$. The eight vector indices form the affine cube
$$
z+ia+jc+ke,\qquad i,j,k\in\{0,1\}.
$$
The sum over shifts $a$ is unnormalized, since the average over $b$ has used the syndrome dimension in the denominator. Each term after the normalized Pauli sum is bounded in modulus by the product of the eight corresponding $h$ values. Indeed
$$
l^{-1}\sum_P|\langle u,Pv\rangle|^4\le\|u\|^4\|v\|^4
$$
by the trivial maximum and Pauli orthogonality for the second power. Apply Hölder to the four matrix elements. Cubes entirely at zero give $F_2(x)$. Those avoiding zero give $F_2(y)\le\delta^4$ by the same elementary estimate.

**Counting cubes meeting zero.** A cube of rank one with image $\{0,a\}$ occurs fourteen times, from seven nonzero linear functionals and two translations. Its total contribution over these images is bounded by $14A^2\sum_{a\ne0}w_a^2$. A plane occurs $4\cdot7\cdot6$ times, by choosing two independent coordinate functionals and a translation. Six ordered bases describe a plane. Each label occurs twice, so the rank-two contribution is bounded by $28AT$.

For rank three there are eight translations for each independent triple $a,b,c$. The seven nonzero labels are those three, $a+b,a+c,a+b+c$, and $b+c$. The middle triple is another ordered independent triple and the change of basis is invertible. Bound $h_{b+c}$ by $\sqrt\delta$ and use Cauchy–Schwarz on the products over the two triples. This bounds the contribution by
$$
8\sqrt{A\delta}\,U,\qquad U=\sum_{a,b,c\ {\rm independent}}w_aw_bw_c .
$$
For each ordered independent pair the third label must avoid its plane. Hence
$$
\delta D-U=\sum_{a,b\ne0,\ a\ne b}w_aw_b(w_a+w_b+w_{a+b})\ge3T .
$$
Indeed a plane with nonzero weights $p,q,r$ contributes $2(pq+pr+qr)(p+q+r)\ge18pqr$, also valid when weights vanish. Since $\delta\le A$, the last two ranks together contribute at most
$$
28AT+8\sqrt{A\delta}\,U\le \frac{28}{3}A(3T+U)
\le\frac{28}{3}A^2 D .
$$
Adding rank one and using $\sum w_a^2=\delta^2-D$ proves the refinement.

**Attainment.** In normal coordinates put one syndrome qubit in the state $\sqrt A\,|0\rangle+\sqrt\delta\,|1\rangle$ and all other qubits in $|0\rangle$. The moment factors over tensor products. Its value here is $(1+16A^2\delta^2+(A-\delta)^4)/2=A^4+14A^2\delta^2+\delta^4$, while the projected value is $A^4$. Thus the leakage-only bound is sharp, and at positive leakage equality requires concentration in a single nonzero syndrome.

### Comparison after a product projection

For a projection onto a product of two local codes the sorted Schmidt amplitudes $\nu_i$ of $x$ are bounded by the corresponding amplitudes $\mu_i$ of $\psi$, by the singular value min–max principle. Removing fixed stabilizer factors preserves $F_k$. The sorted moment has nonnegative coefficients in its amplitudes and includes each $\mu_i^{4k}$ with coefficient at least one. Indeed binary controlled addition removes the second copy of the labels after zero padding. For each shift $a$ the expectation is a phase times the Walsh transform of $\mu_j\mu_{j+a}$. Averaging the even power over characters retains exactly the tuples of XOR zero. Shift zero and equal labels give the terms stated. Thus the sorted moment loses at least

$$
\sum_i(\mu_i^{4k}-\nu_i^{4k})\ge p^{2k-1}\sum_i(\mu_i^2-\nu_i^2)=p^{2k-1}\delta
$$

on compression, where $p$ is the smallest positive $\mu_i^2$.

### Exclusion near rank-eight codes

Use any two dimension-eight local stabilizer codes. Apply [Kang’s three-qubit comparison](https://github.com/d3741141-arch/e27-stabilizer-entropy) only to the compressed state. Homogeneity covers smaller norms. At rank eight and leakage at most one half this yields

$$
F_2(\psi_{\rm CB})-F_2(\psi)\ge
\delta\left[p^3-(14(1-\delta)^2+\delta^2)\delta\right].
$$

Consequently no strict counterexample can have leakage at most $p^3/14$ from even one such product code. This result applies to every positive spectrum of rank eight, with a radius depending on the spectrum. It restricts the competitor and leaves larger leakage open.

## Sharp leakage for every real order at least two

**Theorem.** Let $\Pi$ project onto a nonzero proper stabilizer code in a qubit register of dimension $d$. Write $x=\Pi\psi$, $y=\psi-x$, $\|\psi\|=1$, $A=\|x\|^2=1-\delta\ge1/2$. For real $s=2\alpha\ge4$ set $F_\alpha(v)=d^{-1}\sum_P|\langle v,Pv\rangle|^s$ over the Hermitian tensor Paulis. Then the sharp bound is
$$
F_\alpha(\psi)-F_\alpha(x)
\le \frac{1+(1-2\delta)^s+(4A\delta)^{s/2}}2-A^s .
$$
One can subtract $(2/3-\delta^2)D$ on the right, where $D$ is the sum of products of the weights of ordered distinct nonzero syndromes. In particular equality at positive leakage requires a single occupied nonzero syndrome. No optimality of a sorted Schmidt state is assumed.

**Coordinates.** By a Clifford conjugation take the code to be zero on a string of syndrome qubits. For this reduction, rotate a nontrivial generator to a product of $Z$ operators, use controlled additions to reduce it to a single $Z$ and correct its sign. Commuting generators have only identity or $Z$ there. Clear that position by multiplication and iterate. Write $\psi=\sum_z|z\rangle v_z$ in the resulting coordinates and $w_z=\|v_z\|^2$, so $w_0=A$. All syndrome labels are binary vectors. Set
$$
D=\delta^2-\sum_{z\ne0}w_z^2,\qquad
T=\sum_{a,b\ne0,\ a\ne b}w_aw_bw_{a+b},\qquad
U=\sum_{a,b,c\ {\rm independent}}w_aw_bw_c .
$$
Then $3T+U\le\delta D$. For each ordered independent pair the excluded third labels in the nonzero sum are $a,b,a+b$. Grouping by their plane gives $2(pq+pr+qr)(p+q+r)\ge18pqr$ for the three weights $p,q,r$. We may assume $\delta>0$.

**Zero shift.** Let $P$ now run over Paulis of the remaining register of dimension $l$. Set $a=\langle v_0,Pv_0\rangle$, $b_z=\langle v_z,Pv_z\rangle$ and $c=\sum_{z\ne0}(-1)^{t\cdot z}b_z$, with $t$ uniform on syndrome labels. The contribution with zero syndrome shift, after subtracting $F_\alpha(x)$, is the sum with factor $1/l$ over $P$ of $\mathbb E_t(|a+c|^s-|a|^s)$. Here $|a|\le A$, $|c|\le\delta$, and $\mathbb E_t c=0$.

For $f(u)=|u|^s$ put
$$
g(a,c)=s(s-1)\int_0^1(1-h)|a+hc|^{s-2}\,dh .
$$
It is nonnegative and jointly convex, and $f(a+c)=f(a)+cf'(a)+c^2g(a,c)$. Bound $g(a,c)$ by its chord in $c$ on $[-\delta,\delta]$. The average of its two endpoint values is even and convex in $a$ and hence at most
$$
B=\frac{1+(A-\delta)^s-2A^s}{2\delta^2}.
$$
The absolute half-difference also is at most $B$. Consequently the expected remainder is at most $B(\mathbb E_t c^2+|\mathbb E_t c^3|/\delta)$. By character orthogonality the second moment is $\sum b_z^2$ over nonzero labels and the third is the corresponding sum of $b_i b_j b_{i+j}$ over ordered distinct nonzero pairs $(i,j)$. Pauli orthogonality gives $l^{-1}\sum_P b_z^2=w_z^2$. Using $|b_z|\le w_z$ on one factor and Cauchy–Schwarz on the other two bounds the normalized sum of absolute third moments by $T$. Thus the zero-shift contribution is at most
$$
B(\delta^2-D+T/\delta)\le B\delta^2-\tfrac23D .
$$
Indeed $B\ge1$. It is the second divided difference of $u^s$ at $1,A,A-\delta$. This difference equals the integral of the second derivative over the unit two-simplex evaluated at convex combinations of the three nodes, using ordinary area in the two free barycentric coordinates. This follows by two integrations. Since the derivative of order two is increasing on $[0,1]$, replacing the last two nodes by zero gives the lower bound $f[1,0,0]=1$.

**Nonzero shifts at order two.** For a fixed nonzero shift $a$ the expectation, up to phase, is $\sum_z(-1)^{t\cdot z}\langle v_{z+a},Pv_z\rangle$. In the fourth power averaged over $t$, the four ordered indices have XOR zero. They are $z,z+b,z+c,z+b+c$ for unique $z,b,c$. Together with their translates by $a$ they form an affine binary cube. The normalized sum over $P$ of each product is bounded in absolute value by the product of the eight vector norms. Use Hölder and $l^{-1}\sum_P|\langle u,Pv\rangle|^4\le\|u\|^4\|v\|^4$, which follows from the second moment and the maximum.

Count cubes meeting zero. A line through zero has eight maps with first direction nonzero, since the other two directions and the translation each have two choices. For a plane there are $4(7\cdot6-3\cdot2)=144$ maps, subtracting surjections whose first direction vanishes. Divide by six ordered bases per plane. An independent triple gives eight translations. For this last sum use $\|v_{b+c}\|\le\sqrt\delta$ and Cauchy–Schwarz on the products for $(a,b,c)$ and $(a+b,a+c,a+b+c)$. The latter change of basis is invertible. These three ranks contribute at most
$$
8 A^2(\delta^2-D)+24 A T+8\sqrt{A\delta}\,U .
$$
Cubes avoiding zero contribute the nonzero shifts of $y$. All such expectations are at most $\delta$ in modulus. Their normalized sum of squares is $D$, since the total is $\delta^2$ and the zero shifts contribute $\sum_{z\ne0}w_z^2$. Using $\delta\le A$ and $3T+U\le\delta D$, the complete nonzero-shift fourth moment is at most
$$
8A^2\delta^2+(\delta^2+8A\delta-8A^2)D
\le 8A^2\delta^2+\delta^2 D .
$$

**Real powers.** If a Pauli shifts the syndrome, its expectation on $x/\sqrt A$ is zero. Its two eigenspaces therefore have equal weights on this vector. If its expectation on $\psi$ is $q$, projection onto the eigenspaces and Cauchy–Schwarz give
$$
\sqrt A\le (\sqrt{1+q}+\sqrt{1-q})/2 .
$$
Since $A\ge1/2$, this implies $|q|\le2\sqrt{A\delta}$. Multiply the fourth-moment bound by $(2\sqrt{A\delta})^{s-4}\le1$ and add the zero-shift bound. This proves the theorem. Put one syndrome qubit in $\sqrt A|0\rangle+\sqrt\delta|1\rangle$ and every other qubit in $|0\rangle$. The four single-qubit expectations are $1,2\sqrt{A\delta},0,A-\delta$. Moments multiply over tensor products, proving sharpness.

## A linear dependence on the smallest Schmidt weight

Suppose the order-two sorted comparison is available on the compressed registers. Let $\psi$ have Schmidt rank $r\ge2$ and smallest positive squared amplitude $p$. Project it onto a product of two local stabilizer codes, getting $x$ of squared norm $A=1-\delta\ge1/2$. Denote the original sorted amplitudes by $\mu_i$ and the compressed ones by $\nu_i$, padded with zeros. Write $F_2$ for the normalized sum of fourth powers of Pauli expectations, without renormalizing a vector. Then
$$
F_2(\psi_{\rm CB})-F_2(\psi)\ge
\delta\left[\frac{14p}{r+6}A^2-(14A^2+\delta^2)\delta\right].
$$
For $r=8$ in particular, every competitor with $\delta\le p/15$ obeys the comparison when the compressed registers have three qubits each. Here we use [Kang's result](https://github.com/d3741141-arch/e27-stabilizer-entropy) only on those registers. At zero leakage the original comparison there suffices.

**Proof.** Singular-value monotonicity gives $\nu_i\le\mu_i$. On fixed sorted labels, remove the second copy by controlled additions. The moment of the remaining amplitude vector is a polynomial with nonnegative coefficients in the amplitudes. Indeed the terms at shift $a$ come from the fourth power of the Walsh transform of the products $u_j u_{j+a}$. Averaging over characters retains precisely tuples of XOR zero. In terms of $t_i=u_i^2$, this includes
$$
L(t)=\sum_i t_i^4+14\sum_{i<j}t_i^2t_j^2
$$
with a coordinatewise nondecreasing remainder. For each pair, zero shift supplies six arrangements and shift equal to the label difference supplies eight. With $m=\sum t_i$,
$$
\partial_i L=4t_i^3+28t_i\sum_{j\ne i}t_j^2
\ge t_i\left(4t_i^2+\frac{28(m-t_i)^2}{r-1}\right)
\ge\frac{28}{r+6}t_i m^2.
$$
Along $t_i=(1-s)\nu_i^2+s\mu_i^2$ we have $t_i\ge sp$ and $m\ge A$. Integrate for $0\le s\le1$, using $\sum_i(\mu_i^2-\nu_i^2)=\delta$. The sorted moment therefore loses at least $14pA^2\delta/(r+6)$. Apply the compressed comparison by homogeneity and the majority-code estimate to obtain the result. At $r=8$, use $\delta^2\le A^2$.

## Extending the sharp leakage estimate down to order three halves

Keep the stabilizer projection, $A=1-\delta\ge1/2$, and $D$ defined above. For $3\le s=2\alpha\le4$ we have
$$
F_\alpha(\psi)-F_\alpha(x)
\le \frac{1+(1-2\delta)^s+(4A\delta)^{s/2}}2-A^s-D/24 .
$$
The envelope obtained by dropping the last term is sharp, by the same one-qubit example. Together with the higher-order proof this gives the sharp envelope for all real $\alpha\ge3/2$. The argument below for smaller orders uses a separate concavity estimate.

**Proof.** Assume $\delta>0$. The zero-shift proof still gives $B\delta^2-2D/3$. Indeed $|u|^{s-2}$ is convex even at $s=3$, and the second derivative of $u^s$ on the nonnegative axis is increasing. Let $M_j$ denote the normalized sum of absolute $j$th powers over the nonzero shifts. Orthogonality at power two, subtracting the zero-shift sum $\sum_z w_z^2$, and the preceding fourth-power count give
$$
M_2=2A\delta+D,\qquad M_4\le 8A^2\delta^2+\delta^2D .
$$
Set $t=(s-2)/2$ and $b=4A\delta\le1$. Hölder gives $M_s\le M_2^{1-t}M_4^t$. Apply weighted arithmetic-geometric mean after dividing the two factors by $b/2$ and $b^2/2$, respectively. This yields
$$
M_s\le b^{s/2}/2+b^t(1-t+t\delta/(4A))D
\le b^{s/2}/2+5D/8
$$
since $1/2\le t\le1$. The difference $2/3-5/8=1/24$ proves the assertion. In particular the sharp envelope at positive leakage requires all leaked weight to have a single syndrome.

## A rank-eight test independent of the last three weights

Let $p_1\ge\cdots\ge p_8$ be the squared Schmidt amplitudes. Use labels $0,\ldots,7$ in binary order, with $p_i$ at label $i-1$. Project onto a product of two local stabilizer codes, with lost squared norm $\delta\le1/2$, with the projected vector left unnormalized. Assume the order-two sorted comparison on the compressed registers. It suffices here to use three logical qubits on each side, where the needed input is [Kang's result](https://github.com/d3741141-arch/e27-stabilizer-entropy). The sorted comparison for this competitor holds whenever
$$
\delta\le 2p_3p_4p_5 .
$$
This condition can stay positive even as all three final weights go to zero.

**Proof.** For a nonnegative vector $t$ of squared amplitudes on the eight labels consider the polynomial
$$
R(t)=\sum_i t_i^4+14\sum_{i<j}t_i^2t_j^2
+168\sum_{P}\prod_{i\in P} t_i ,
$$
where $P$ runs over the affine planes of four binary labels, converted to positions by adding one. The sorted moment is $R$ plus a coordinatewise nondecreasing function. Indeed remove one copy of the common label by controlled additions. The fourth power Walsh expansion at shift $a$ retains tuples $z,z+b,z+c,z+b+c$ together with their four translates by $a$. Each summand is a product of eight nonnegative amplitudes. Constant tuples of the full cube give the first sum. An affine line gives $2(2^3-1)=14$ maps. An affine plane gives four translations times $(8-1)(8-2)=42$ surjective linear maps, counting independent rows of a two by three binary matrix in plane coordinates. Each of its four points occurs twice. All higher rank terms are nondecreasing.

Every partial derivative of $R$ at $p$ is at least $112p_3p_4p_5$. For the first four positions use the plane on labels $0,1,2,3$. For labels $5,6,7$ use the plane on $0,4,j,j+4$ with $j=1,2,3$ respectively. The other three weights in each plane have product at least $p_3p_4p_5$. Label $4$ itself requires a different argument. Its pair terms give at least
$$
28p_5(p_1^2+p_2^2+p_3^2+p_4^2)\ge112p_3p_4p_5
$$
by the arithmetic-geometric mean inequality applied to each consecutive pair.

Let $q_i$ be the squared singular values after compression, padded by zeros. Then $q_i\le p_i$ by the singular-value min-max principle for contractions on both sides. Along $(1-u)q+up$ each partial derivative is at least $u^3$ times its value at $p$, by nonnegativity of the coefficients. The sorted moment loses at least $\delta\min_i\partial_i R(p)/4$ by integration, since $\sum_i(p_i-q_i)=\delta$. The compressed comparison applies by homogeneity. The leakage estimate at $s=4$ costs at most $14(1-\delta)^2\delta^2+\delta^4\le14\delta^2$. Thus the more precise sufficient condition $\delta\le\min_i\partial_i R(p)/56$ implies the comparison and contains the stated range.

## The sharp leakage envelope for every real order above one

**Theorem.** For the stabilizer projection and syndromes above, put $s=2\alpha>2$, $A=1-\delta\ge1/2$ and $D=\delta^2-\sum_{z\ne0}w_z^2$. Then
$$
F_\alpha(\psi)-F_\alpha(x)\le
\frac{1+(1-2\delta)^s+(4A\delta)^{s/2}}{2}-A^s-\kappa_s D ,
$$
where one may take $\kappa_s=(s-2)(7-2s)/8$ for $2<s\le3$, $1/24$ for $3<s<4$ and $2/3-\delta^2$ for $s\ge4$. It is the envelope obtained by deleting the spread penalty that is sharp. No optimality of $\kappa_s$ is asserted.

For $\delta>0$, equality in that envelope holds exactly as follows. In the decoded stabilizer coordinates there is just one other occupied syndrome. The unit logical vector of the zero syndrome is a stabilizer state. The other unit logical vector is obtained from it by a Hermitian logical Pauli and a phase in $\{1,-1,i,-i\}$. The phase is relative to the first vector, using Hermitian Pauli representatives in a fixed Clifford decoding. At zero leakage every state in the code gives equality.

**A two-variable estimate.** It remains to prove the bound for $2<s\le3$. Define
$$
H(a,b)=\tfrac12(|a+b|^s+|a-b|^s)-|a|^s .
$$
It is nonnegative and even in both arguments. For $0<w\le A$ let $G(X,Y)=H(A\sqrt X,w\sqrt Y)$ and $h=G(1,1)$. There is a real $\gamma$ for which
$$
G(X,Y)\le\gamma X+(h-\gamma)Y\qquad(0\le X,Y\le1).
$$
Only the two outer edges require concavity. For $0<b<a$ expand
$$
H(a,b)=\sum_{j\ge1}\binom{s}{2j}a^{s-2j}b^{2j}.
$$
The first term is concave in each squared variable separately. All subsequent coefficients are nonpositive, the powers of $a^2$ are negative, and the powers of $b^2$ are integers at least two. Thus each term is separately concave. For $0<a<b$ use the expansion with $a,b$ interchanged and include $b^s-a^s$. This gives concavity in $a^2$ on that interval. The derivatives agree at $a=b>0$ directly from the defining formula. Continuity extends the edge inequalities to their endpoints. Hence $G(X,1)$ and $G(1,Y)$ are concave, the latter because $w\le A$.

At $(1,1)$ homogeneity gives $G_X+G_Y=sh/2\ge h$. Choose $h-G_Y\le\gamma\le G_X$. The two tangent inequalities prove the claim on the edges. Scale to the whole square using nonnegativity and homogeneity of degree $s/2>1$.

**Zero shift.** Assume $\delta>0$ and choose a heaviest nonzero syndrome of weight $w$. Put $R=\sum w_z^2$ over the remaining nonzero syndromes. For the real logical expectations $a_P,b_P$ on the unnormalized zero and chosen components, Pauli orthogonality gives
$$
l^{-1}\sum_P a_P^2=A^2,\qquad l^{-1}\sum_P b_P^2=w^2
$$
in logical dimension $l$. Applying the square estimate at $X=a_P^2/A^2$, $Y=b_P^2/w^2$ bounds the normalized sum of $H(a_P,b_P)$ by $H(A,w)$.

Condition on the Walsh sign of the chosen syndrome. The residual signed sum has conditional mean zero because any two distinct nonzero binary labels are linearly independent. Along the Taylor segment the modulus of the total expectation is at most one by the sum of the weights. The second derivative of $|u|^s$ is bounded by $s(s-1)$ there. Averaging the conditional Taylor bound and then applying Walsh and Pauli orthogonality costs at most $s(s-1)R/2$. Pairwise sign independence suffices.

For $0<b\le\delta$,
$$
\frac{dH(A,b)}{d(b^2)}
=\frac{s}{4b}\big((A+b)^{s-1}-(A-b)^{s-1}\big)\ge s/2 .
$$
Indeed the interval average of the concave function $(s-1)u^{s-2}$ on $[A-b,A+b]$ decreases with $b$ by comparing the integral with the endpoint trapezoid. At $b=\delta$ it equals $(1-(1-2\delta)^{s-1})/(2\delta)\ge1$. Since $R\le w(\delta-w)\le D/2$ and $\delta^2-w^2=D+R$, the zero-shift gain is at most
$$
H(A,\delta)-sD/2+s(s-2)R/2
\le H(A,\delta)-\big(1-(s-2)^2/4\big)D .
$$

**Nonzero shifts.** Put $t=(s-2)/2$ and $b=4A\delta$. Use the preceding second and fourth moment bounds $M_2=b/2+D$ and $M_4\le b^2/2+\delta^2D$. Interpolation and the weighted arithmetic-geometric mean inequality give
$$
M_s\le b^{s/2}/2+b^t(1-t+t\delta/(4A))D
\le b^{s/2}/2+(1-3t/4)D .
$$
Subtracting yields the stated positive coefficient. The higher powers were proved above.

**Equality.** All coefficients are positive, so equality without the penalty forces $D=0$. At positive leakage only two syndrome components remain. Denote their unit logical vectors by $u,v$. The zero-shift and nonzero-shift bounds must each be attained. In the latter, the sum of squares is $2A\delta$ in normalized measure and the modulus bound is $2\sqrt{A\delta}$. Therefore every nonzero-shift expectation has modulus zero or $2\sqrt{A\delta}$, since $s>2$. After a binary change of syndrome coordinates the two labels differ in just the first bit. The $X$ and $Y$ couplings there read the real and imaginary parts of $\langle u,Pv\rangle$ up to sign and the common factor $2\sqrt{A\delta}$. Each overlap is thus zero or a fourth root of unity.

Exactly $l$ overlaps have modulus one by Parseval. Choose one corresponding Pauli $P_0$. Every contributing $P$ takes $v$ to a phase times $u$, so the $l$ distinct labels $P P_0$ modulo phase stabilize the line of $u$. They commute because anticommuting operators have no common eigenvector. They form the full stabilizer label group of a pure stabilizer state, since a commuting Pauli group modulo phase has at most $l$ labels. Also $v=i^jP_0u$ for some integer $j$. Conversely in this configuration the overlaps have precisely the required values. Logical diagonal expectations are supported on the same $l$ labels for both vectors, with modulus one on that support. Their symmetric sign average therefore realizes $H(A,\delta)$. This proves both directions.

## A finite test using ordered losses

Retain the rank-eight compression and its sorted fourth-moment comparison on the smaller registers. The following sufficient test uses all eight original weights and the total leakage $\delta\le1/2$. It neither requires knowledge of the compressed singular values nor assumes a particular distribution of the losses.

For $1\le i\le8$ define
$$
b_i=\max\left(0,\ \max_{i\le j\le8}\{p_j-\delta/(j-i+1)\}\right),
\qquad g_i=\int_0^1\partial_i R((1-t)b+tp)\,dt .
$$
Minimize $\sum_i g_i(p_i-z_i)$ subject to $0\le z_i\le p_i$, $z_i\ge z_{i+1}$ for $i<8$ and $\sum_i z_i=1-\delta$. Call the minimum $L$. The comparison follows whenever
$$
L\ge14(1-\delta)^2\delta^2+\delta^4 .
$$
If $D$ is known one may subtract $(2/3-\delta^2)D$ on the right. All integrals are of cubics. For example the integral is the sum of the two endpoint values and four times the midpoint value, divided by six.

**Proof.** For the true compressed weights, $\delta\ge\sum_{h=i}^j(p_h-q_h)\ge(j-i+1)(p_j-q_i)$. Thus $q_i\ge b_i$. All partial derivatives of $R$ are coordinatewise nondecreasing on the nonnegative orthant. Integrating along the true segment from $q$ to $p$ therefore gives a loss at least $\sum_i g_i(p_i-q_i)\ge L$. The remaining terms in the sorted expansion are nondecreasing too. Use the sharp fourth-moment envelope. Since $b\ge0$, homogeneity yields $g_i\ge\partial_i R(p)/4$, so this test includes the derivative test above. At fixed positive $p$ and $\delta\downarrow0$ each $g_i$ tends to $\partial_i R(p)$, retaining the full first-order coefficient.

## Stability of the equality description

Fix $0<\delta\le1/2$ and $s>2$. Let $\Delta$ be the deficit from the sharp envelope for $F_\alpha(\psi)-F_\alpha(x)$ before the spread penalty. Write
$$
C_s=2s/\sqrt\delta+2s(2s-1),\quad
T=\delta-\max_{z\ne0} w_z,\quad
\eta=\frac{2(\Delta+C_s T)}
{\min(1,(s-2)/2)(4A\delta)^{s/2}} .
$$
Then $T\le\Delta/(\kappa_s\delta)$ and the distance in vector norm from $\psi$ to an equality state at this same leakage is at most
$$
\sqrt{2T}+64\sqrt\eta .
$$
In particular the squared distance is at most a constant depending only on $s,\delta$ times $\Delta$, independent of the logical and syndrome dimensions. The constants need not stay bounded at zero leakage or order one.

**Removing the tail.** The first inequality follows from $\delta^2-D\le\delta\max w_z$. Keep the zero component and the largest other component, increasing the latter's norm to $\sqrt\delta$ to form $\psi_0$. Then $\|h\|^2\le2T$ for $h=\psi-\psi_0$. The projection $x$ is unchanged. The component of $h$ inside the two retained syndromes has norm at most $T/\sqrt\delta$. On the straight segment of vectors of norm at most one joining these states the first and second directional derivatives of $F_\alpha$ in any direction $k$ are bounded in absolute value by $2s\|k\|$ and $2s(2s-1)\|k\|^2$. Indeed for a Pauli expectation $a$ the normalized sums of $a^2,(a')^2,(a'')^2$ are at most $1,4\|k\|^2,4\|k\|^4$ by matrix orthogonality. Apply the chain rule and Cauchy-Schwarz using $|a|\le1$. At $\psi_0$ the first derivative against the omitted syndromes is zero. Each Pauli with nonzero expectation there maps the two retained syndromes to themselves as a set. Taylor's inequality now bounds the deficit of $\psi_0$ by $\Delta+C_s T$. Keeping the vanishing first variation is important for the rate.

**Finding a common stabilizer.** Let $u,v$ be the normalized logical vectors of $\psi_0$ and $l$ their dimension. For each Hermitian logical Pauli $P$ put $c_P=\langle u,Pv\rangle$. The nonzero-shift contribution of this state is exactly
$$
\frac{(4A\delta)^{s/2}}{2l}
\sum_P (|\operatorname{Re} c_P|^s+|\operatorname{Im} c_P|^s).
$$
The zero-shift estimate holds separately. By Parseval $\sum_P|c_P|^2=l$. Since $1-t^{(s-2)/2}\ge\min(1,(s-2)/2)(1-t)$ on $[0,1]$, we obtain
$$
\sum_{P}\sum_{a\in\{\operatorname{Re},\operatorname{Im}\}}
(a(c_P))^2(1-(a(c_P))^2)\le l\eta .
$$
Here the inner sum uses the two coordinate projections. We can suppose $\eta<1/1000$, since otherwise the asserted bound exceeds two. Call a label good if its larger squared coordinate is $1-e_P>0.99$. The total squared mass of coordinates at most $0.99$ is at most $100l\eta$. Hence more than $0.9l$ labels are good and $\sum_{\rm good}e_P\le l\eta/0.99$. Some good $P_0$ has $e_{P_0}\le2\eta$. For each good label, a fourth root of unity times $Pv$ lies within $\sqrt{2e_P}$ of $u$.

The label of $P P_0$ therefore has squared expectation at $u$ at least $1-4(e_P+e_{P_0})$, by the triangle inequality and $1-|\langle u,w\rangle|^2\le\|u-w\|^2$ for unit vectors. These squared expectations exceed $1/2$. The labels must commute pairwise, since the sum of squared expectations for anticommuting Hermitian Paulis is at most one by squaring their real linear combinations. The subgroup generated modulo phases is isotropic in the binary symplectic space, so it has at most $l$ labels. Since its order is a power of two exceeding $l/2$, it has exactly $l$ labels.

In the simultaneous eigenbasis let $p_i$ be the squared amplitudes of $u$. The average squared expectation on this group equals $\sum_i p_i^2$ by Walsh orthogonality, after Clifford diagonalization. The missing labels and the estimates on good labels give
$$
1-\max_i p_i\le1-\sum_i p_i^2
\le(100+4/0.99+8)\eta<113\eta .
$$
Thus $u$ is within $\sqrt{226\eta}$ of a unit stabilizer vector $u_0$ with appropriate phase. The vector $v$ is within $\sqrt{226\eta}+2\sqrt\eta$ of a fourth root of unity times $P_0u_0$. Substitution in the two components gives an equality state at distance less than $64\sqrt\eta$ from $\psi_0$ when $\eta>0$. At $\eta=0$ equality already holds. Adding the tail cost proves the assertion.

## Stability as the leakage tends to zero

Let $s>2$ be fixed. For $0<\delta\le1/2$ define $T_0$ to be the total weight outside syndrome zero and a heaviest remaining syndrome. Let $u,v$ be the unit vectors on these two syndromes, without changing their relative phase. Let $\Delta_0$ be the loss from the sharp envelope without the spread penalty. Uniformly in register size and leakage,
$$
\begin{aligned}
T_0/\delta &\le C(s)\Delta_0/\delta^{s/2},\\
\|u-u_0\|^2+\|v-v_0\|^2 &\le C(s)\Delta_0/\delta^{s/2}
\end{aligned}
$$
for a logical stabilizer pair $u_0,v_0$ satisfying the equality conditions above. The constant need only depend on $s$. In the second inequality the exponent $s/2$ cannot be decreased when distance is measured on the two normalized components.

**A stronger spread estimate at small leakage.** Write $b=4A\delta$ and retain the negative term from the fourth-power count for the nonzero shifts. With $D=\delta^2-\sum_{z\ne0}w_z^2$ and $M_j$ the normalized moment of the nonzero shifts,
$$
M_2=b/2+D,\qquad
M_4\le b^2/2+(\delta^2+8A\delta-8A^2)D .
$$
For $\delta\le1/8$ the last coefficient is at most $-4$. If $s\ge4$, use $M_s\le b^{(s-4)/2}M_4$. If $2<s<4$, put $q=(s-2)/2$. Interpolation and the weighted arithmetic-geometric mean give
$$
M_s\le b^q[(1-q)M_2+qM_4/b]
\le b^{s/2}/2+b^q(1-q-4q/b)D .
$$
For $b\le2q$ the last coefficient of $D$ is at most $-2q b^{q-1}$. In both cases the zero-shift gain is separately bounded by its two-syndrome benchmark, by the estimates above. Thus for sufficiently small $\delta$,
$$
\Delta_0\ge b^{s/2}/2-M_s\ge c(s)\delta^{s/2-2}D .
$$
For larger $\delta$ up to $1/2$ the earlier positive spread penalty gives the last bound with a possibly smaller positive constant. Since $D\ge\delta T_0$, this proves the first assertion.

**Restoring the second component.** Transfer the omitted weight to the heaviest nonzero syndrome to form $\psi_0$ as above. We compare only the nonzero shifts. On the straight segment from $\psi_0$ to $\psi$ the norm is at most one, the zero component is fixed, and the remaining norm is at most $\sqrt\delta$. Each nonzero-shift expectation $a$ has magnitude at most $2\sqrt\delta+\delta$, by expanding around the zero component. The normalized sum of $a^2$ over these labels is at most $3\delta$ by Parseval applied to the density matrix minus the rank-one matrix formed from the zero component. The squared Hilbert-Schmidt norm of this difference is at most $2A\delta+\delta^2$.

Consequently the first and second directional derivatives of $M_s$ in any unit direction are bounded by $C(s)\delta^{(s-1)/2}$ and $C(s)\delta^{(s-2)/2}$, respectively. Indeed factor out the supremum of $|a|^{s-2}$ and use Cauchy-Schwarz, with the normalized sums of squared first and second derivatives of $a$ each at most four by matrix orthogonality. At $\psi_0$ the first derivative vanishes in the omitted components. The change on the retained components has norm at most $T_0/\sqrt\delta$ and the full squared change is at most $2T_0$. Taylor's theorem yields
$$
|M_s(\psi)-M_s(\psi_0)|\le C(s)\delta^{s/2-1}T_0\le C(s)\Delta_0 .
$$
The zero-shift estimate for the original vector gives $b^{s/2}/2-M_s(\psi_0)\le C(s)\Delta_0$. Apply the overlap argument above to this two-component deficit, dividing by $b^{s/2}$ as in the real and imaginary coordinate estimate. That argument approximates each normalized vector separately, with squared error bounded by a constant times the normalized deficit. If this ratio is large, a fixed equality pair suffices by the trivial distance bound. This proves the second assertion.

Finally take a one-dimensional logical space, two occupied syndromes and relative phase $\pi/4$. The zero-shift term is exact and the deficit equals
$$
b^{s/2}(1-2^{1-s/2})/2 .
$$
The normalized pair has distance bounded away from every pair with fourth-root relative phase, even allowing a common phase. This proves sharpness for the stated metric. The comparison imposes no prescribed Schmidt spectrum on the replacement.

## The entropy endpoint and stability at order one

For a possibly unnormalized vector $z$ define
$$
H(z)=-d^{-1}\sum_P |\langle z,Pz\rangle|^2\log|\langle z,Pz\rangle|^2
$$
using $0\log0=0$ and natural logarithms. For a unit vector this is the Shannon entropy of the Pauli probability list minus $\log d$. In the projection comparison $x=\Pi\psi$ is left unnormalized. Put $a=1-2\delta$, $b=4A\delta$ and
$$
E=H(\psi)-H(x)+
\frac{a^2\log a^2+b\log b}{2}-A^2\log A^2 .
$$
Then $E\ge3D/4$. The bound $E\ge0$ is sharp. At $0<\delta\le1/2$ equality holds exactly for the same two-syndrome stabilizer pairs with fourth-root relative phase as at real orders above one. At zero leakage the difference is identically zero.

There is an absolute constant $C$ such that with the same notation for the heaviest other syndrome and its unit vectors,
$$
T_0\le CE,\qquad
\|u-u_0\|^2+\|v-v_0\|^2\le CE/\delta
$$
for some equality pair. The factor $1/\delta$ is of optimal order for the normalized vectors.

**Proof.** Put $\alpha=1+q$. The real-order envelope deficit vanishes at $q=0$ because $F_1(\psi)=1$ and $F_1(x)=A^2$. Its right derivative is $E$ by finite summation. The spread coefficient divided by $q$ tends to $3/4$. This already gives the first inequality. To avoid losing phase information at the endpoint, keep $M_4$ in the interpolation. Write $L=M_2-M_4/b\ge0$ for positive leakage, using the nonzero-shift modulus bound. For $0<q\le1/2$ the nonzero shifts contribute at most
$$
b^q[(1-q)M_2+qM_4/b]=b^q(b/2+D-qL).
$$
The zero-shift bound above saves $(1-q^2)D$. After subtraction and division by $q$, passage to zero gives
$$
E\ge L-D\log b\ge L.
$$
When $D=0$ and $L=0$ exactly two components remain and every nonzero-shift squared expectation is zero or $b$. The overlap argument in the equality proof now applies without taking a derivative of any eigenvector. Conversely every such pair achieves equality at all orders.

For $\delta\le1/8$ the stronger fourth-moment bound gives $L\ge D+4D/b\ge D/\delta$. Otherwise use $D\le4E/3$. Since $D\ge\delta T_0$, this proves the first stability estimate uniformly. Transfer the omitted mass to the heaviest other component as in the proof for $s=4$, obtaining $\psi_0$. The fourth-moment cost on the nonzero shifts is at most $C\delta T_0$. Thus
$$
b^2/2-M_4(\psi_0)\le b(L-D)+C\delta T_0\le C'\delta E.
$$
Divide by $b^2\ge4\delta^2$ and apply the normalized two-vector overlap estimate at fourth power. This proves the second estimate, including the range of large normalized error where the trivial bound suffices. For a logical space of dimension one and relative phase $\pi/4$, direct differentiation gives $E=b\log(2)/2$. The distance of the normalized pair from the equality pairs stays bounded below. This proves the claimed order. The result controls comparison with the projection at the Shannon endpoint. A separate argument is required to optimize the projected state at a given Schmidt spectrum.

## Entropy of the distribution outside the code

For $0<\delta\le1/2$ let $h$ be the ordinary Shannon entropy of the list $(w_z/\delta)_{z\ne0}$, with natural logarithms. Then the projection excess satisfies
$$
E\ge 2A\delta h-4\sqrt{(2A\delta+D)D}-D\log b .
$$
In particular the error below $2A\delta h$ is at most $4\sqrt2\,\delta^{3/2}$ regardless of the number of syndromes. At each fixed positive $\delta$ the coefficient $2A\delta$ of $h$ cannot be increased with any additive error bounded independently of dimension.

**Proof.** For a nonzero shift $z$ write $f$ for the Pauli expectation, ignoring a common phase. It is the Walsh transform of the list of overlaps between components at $y$ and $y+z$, with a logical Pauli inserted. Let $g$ retain only the terms $y=0,z$. Use the average over Walsh characters and the sum over logical Paulis divided by the logical dimension, denoted together by brackets. By Walsh and Pauli orthogonality,
$$
\begin{aligned}
\langle |g|^2\rangle &=2Aw_z,\qquad
\langle |f|^2\rangle=2Aw_z+\langle |f-g|^2\rangle,\\
\sum_{z\ne0}\langle |f-g|^2\rangle&=D .
\end{aligned}
$$
Indeed each ordered pair contributes its product of weights to the squared norm. Here $|g|\le r_z=2\sqrt{Aw_z}$ and $|f|\le\sqrt b$. Differentiating the zero-shift estimate as in the endpoint argument, but retaining the actual shifted expectations, gives
$$
E\ge \sum_{z\ne0}\langle |f|^2\log(b/|f|^2)\rangle-D\log b.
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

**Sharp growth.** Take the code to consist of the zero basis vector in dimension $d$, with amplitude $\sqrt A$ there and amplitude $\sqrt w$ at all other points, $w=\delta/(d-1)$. Then $h=\log(d-1)$. For each nonzero shift, the trivial character gives $2\sqrt{Aw}+(d-2)w$. Among the other characters, $d/2-1$ give $2\sqrt{Aw}-2w$ and the rest give zero by cancellation. The latter nonzero values therefore contribute $2A\delta\log(d-1)+O_\delta(1)$ after normalized summation over all nonzero shifts. The trivial-character terms and the zero-shift contribution are bounded for fixed $\delta$. Hence $E/h\to2A\delta$. This argument permits zero logical qubits, or one may tensor a fixed stabilizer state onto every component.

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

For a fixed rank-eight compression, a class of $m$ equally weighted characters with $s<t$ can attain the scalar bound only if $m(1-t)/(1-u)$ is an integer. Otherwise the inequality is strict by the unique radial weights. This additional obstruction requires no independence between different minors of the frame.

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

## Quantitative rigidity of the rank-eight determinant correction

We give a support estimate for the determinant step, independent of the two-probe bound. We then state exactly how that bound enters the conclusion for optimizers. Use the normalization of the Saturnboots preprint. All projections below are orthogonal and all norms with subscript $F$ are Frobenius norms.

### From skew overlaps to a code

Let $U$ be any complex orthonormal eight-frame in qubit dimension $D\ge8$, $P=UU^*$ and $m=D/2$. For Hermitian Pauli labels $t$ let $W_t^\top=\epsilon_t W_t$. Thus $\epsilon_t=(-1)^{x\cdot z}$ for displacement and phase labels $t=(x,z)$. Write
$$
T_t=U^* W_t\overline U,\qquad
x_t=\|T_t\|_F^2/8,\qquad
\delta=m^{-1}\sum_{\epsilon_t=-1}x_t(1-x_t).
$$
Let $\ell(P)$ be the least $1-\operatorname{tr}(PQ)/8$ over all eight-dimensional stabilizer codes with projector $Q$. Then
$$
\ell(P)\le32768\,\delta .
$$
In particular $\delta=0$ forces such a support. The constants are uniform in the register size.

**Proof.** The overlap $x_t=\operatorname{tr}(P W_t\overline P W_t)/8$ lies in $[0,1]$. Its sum over all labels is $8D$ by Pauli averaging. The sum over skew labels is $7D/2$. Indeed $W_t/\sqrt D$ for these labels is an orthonormal basis of skew matrices. For every two different columns the squared matrix entries sum to $D/2$ because the skew part of the outer product of the two columns with transpose has squared norm $1/2$. The eight diagonal entries vanish.

Assume $\delta<1/32768$, since the other case is automatic. Put $\alpha=64\delta<1/512$. Take $A$ to consist of the skew labels with $x_t\ge1-\alpha$. The omitted skew mass is at most $m/64$ by the definition of $\delta$, also at zero by direct inspection. Thus $|A|\ge(7/2-1/128)D$. Fix $a\in A$, put $B=A+a$ and let $K$ be its binary span.

Each antiunitary $W_t$ followed on its right by complex conjugation, for $t\in A$, moves $P$ by at most $4\sqrt\alpha$ in Frobenius distance, since the squared distance is $16(1-x_t)$. A word of length $j$ costs at most $4j\sqrt\alpha$ by isometry. Up to phase its label is the sum, with conjugation remaining precisely at odd length. Every element of the sevenfold sum of $B$ uses at most eight labels of $A$ in an even word. Thus its ordinary overlap $\operatorname{tr}(P W_t P W_t)/8$ is at least $1-64\alpha$. These ordinary overlaps also sum to $8D$. The sevenfold sum therefore has size at most $64D/7$.

Every element of $K$ is a sum of at most five elements of $B$. Otherwise a shortest path with steps in $B$ and length at least six has vertices at steps zero, three and six whose translates of $B$ are disjoint. An intersection would join two vertices in at most two steps. All three translates lie in the sevenfold sum since $0\in B$, contradicting $3|B|>64D/7$. Consequently $|K|$ is either $4D$ or $8D$.

If $|K|=4D$, more than three quarters of $a+K$ are skew. A binary quadratic sign on an affine space is either constant or has mean of modulus at most $1/2$. Indeed for nonzero polar form choose two directions with pairing one. On every parallel four-point square the product of the signs is negative, giving the bound. For zero polar form a nonconstant affine character is balanced. Hence all of $a+K$ would be skew. Each of its labels is represented by an odd word of length at most seven. This gives skew mass at least $4D(1-49\alpha)>7D/2$, impossible.

Now $|K|=8D$. Every label in $K$ has an even word of length at most six. Write $L=K^\perp$ for the symplectic orthogonal, of size $D/8$. Averaging the ordinary overlaps over $K$ cancels all Pauli coefficients outside $L$. Consequently
$$
\frac1{|L|}\sum_{t\in L}\left(\frac{\operatorname{tr}(PW_t)}8\right)^2\ge1-36\alpha .
$$
The labels with squared expectation above one half in the state $P/8$ commute, since a real linear combination of two anticommuting Paulis squares to the sum of the squares of its coefficients times the identity. These labels occupy more than half of $L$ by the last inequality. They span it, so $L$ is isotropic. Choose signs on independent generators and multiply to make a commuting group. Its joint spectral projections $Q_i$ have rank eight, by expanding each projection and taking the trace. Character orthogonality identifies the last average with $\sum_i(\operatorname{tr}(PQ_i)/8)^2$. The probabilities sum to one, so their maximum is at least this large. This proves the bound since $36\alpha=2304\delta$.

### Extension to other support ranks

The geometric argument also detects the nearest allowed code dimension. Let $r\ge8$ be an integer at most $D$. Use $r$ columns in $U$, define $x_t$ with divisor $r$ and use the same $\delta$ with $m=D/2$. If $\delta<1/32768$, there is a stabilizer code $Q$ of some power-of-two rank $k$ such that
$$
|k-r|\le 3456 r\delta,\qquad
\|P-Q\|_F^2\le 8064 r\delta .
$$
If $r$ is a power of two then $k=r$. No determinant comparison beyond rank eight is required.

**Proof.** Now the ordinary overlap sum is $rD$, the skew sum is $(r-1)D/2$, and the distances for an individual label are bounded by $\sqrt{2r\alpha}$ at the same threshold. With $A,B,K$ as before,
$$
|A|\ge ((r-1)/2-1/128)D,\qquad
|7B|\le rD/(1-64\alpha)<3|A|.
$$
Here $7B$ denotes a sevenfold sum. The disjoint translates argument thus gives length at most five in $B$. All ordinary overlaps on $K$ are at least $1-36\alpha$. The number of skew labels on $a+K$ is at most $(|K|+D)/2$. Indeed the Fourier transform of the quadratic sign $\epsilon$ on the full label space has constant absolute value $D$ by first summing in the phase variable. Expanding the coset indicator in characters proves that the absolute sign sum on the coset is at most $D$. Hence, writing $k=|K|/D$ and $\beta=36\alpha$,
$$
r-2-1/64\le k\le r/(1-\beta).
$$
In particular $k$ is an integral power of two. For $r=8$ this already forces $k=8$. For $r\ge9$ one has $k/r>3/4$.

Put $L=K^\perp$. Averaging the expectations squared of the state $P/r$ over $L$ gives at least $(k/r)(1-\beta)>1/2$ by the same Pauli expansion. If $L$ contained an anticommuting pair, split it into cosets of the binary plane they span. In coordinates taking that pair to the first Pauli $X,Z$, each coset consists up to signs of the four first-qubit Paulis tensored with one fixed Hermitian Pauli $T$ on the rest. These coordinates exist by choosing an eigenbasis of one member and its image under the other. The partial trace of $(I\otimes T)P/r$ over the rest has trace norm at most one by duality, testing against arbitrary contractions of the first qubit. Its squared Frobenius norm is at most one. Parseval on the first qubit bounds the sum of the four squared expectations by two, a contradiction.

Thus $L$ is isotropic, with code projectors $Q_i$ of rank $k$. For $p_i=\operatorname{tr}(PQ_i)/r$ we have $\sum_i p_i^2\ge(k/r)(1-\beta)$ and $p_i\le k/r$. Choose $Q$ at the largest $p_i$. If $b=k/r<1$, then $\sum p_i^2\le b^2+(1-b)^2$ by concentration under the cap. Hence $(1-b)(2b-1)\le b\beta$ and $1-b\le3\beta/2$. If $b\ge1$, the upper bound for $k$ gives $b-1\le3\beta/2$ as well. Finally
$$
\|P-Q\|_F^2/r=1+b-2\max_i p_i\le1-b+2b\beta .
$$
For $b\le1$ this is at most $7\beta/2$, and for $b\ge1$ at most $2\beta$. Substitution of $\beta=2304\delta$ proves both bounds.

### Keeping the loss in the determinant step

Put $N=U\operatorname{diag}(\mu)U^*$, $A_4=\Lambda^4 N$, $H=(4D)^{-1}\sum_t\Lambda^4 W_t$, $L_4=\operatorname{tr}(H A_4^2)$ and $Q_4=\operatorname{tr}(H A_4 H A_4)$. Put $M=\prod_i\mu_i$. The determinant argument in Section 3 of the cited preprint, with its last inequality left unrounded, gives
$$
Q_4\le L_4+(14-2\delta)M.
$$

Here are details of the loss and its normalization. For a skew matrix $S$ let $\phi(S)$ be half the exterior square of the two-form with coordinates $S_{ij}$ for $i<j$. Then
$$
H=(3m)^{-1}\sum_{\epsilon_t=-1}|\phi(W_t)\rangle\langle\phi(W_t)|.
$$
Indeed the two-forms of the skew Paulis divided by $\sqrt m$ are an orthonormal basis and transform under $\Lambda^2 W_s$ by the distinct signs $\epsilon_s(-1)^{[s,t]}$. Averaging two copies keeps exactly the equal-label tensors. Compress to four-forms using the isometry with adjoint given by exterior multiplication divided by $\sqrt6$, from the six ordered splits. Multiplication by $D/4$ gives the formula.

For $S=NW_tN^\top$, $\phi(S)=A_4\phi(W_t)$. A skew unitary congruence decomposition has at most four blocks with nonnegative sizes $s_i$. Indeed the antilinear map $z\mapsto S\bar z$ squares to $-SS^*$ and on each positive eigenspace, after rescaling, pairs orthogonal unit vectors. The six possible coefficients of $\phi(S)$ are the edge weights $s_i s_j$ on four vertices. For each opposite pair choose one edge proportionally to its weight and assign it their sum, ignoring zero pairs. The expected four-form is unchanged. A selection is a star or a triangle. On a star the wedges share a fixed occupied direction. On a triangle they use at most six directions. In both cases $H^{1/2}$ is contractive by the uniform occupation identity and the rank-seven compression bound of [Sierant](https://arxiv.org/html/2609.13106v2), respectively. For the star, with occupation projection $n$ and invariant projection $\Pi=4H/D$, use $\Pi n\Pi=(4/D)\Pi$ to get $\|H^{1/2}n\|\le1$. Convexity of the squared norm bounds $\|H^{1/2}\phi(S)\|^2$ by $\|\phi(S)\|^2+6\prod_i s_i$.

The product is $M|\operatorname{Pf}T_t|$ by the top exterior power on the eight-frame. The compression is a contraction. Its four paired singular values give $|\operatorname{Pf}T_t|\le x_t^2$ by the arithmetic-geometric mean inequality on their squares. Sum over skew labels and divide by $3m$. Since $\sum x_t^2=(7-\delta)m$ on these labels, the asserted bound follows. The code estimate thus strengthens this determinant inequality even without a theorem comparing $L_4$ to its ordered value.

### Consequence of the signed overlap estimate

Write $G$ for the diagonal-frame moment, $L_4^*$ for the reference value, and $\mathcal D$ for the defect in Sierant's sector identity. Use the proved auxiliary bound $168(L_4-L_4^*)\le\mathcal D$ of the Saturnboots preprint, equation (8), for the frames under consideration. Sections 2 through 10 of the companion proof establish this bound, with an additional nonnegative term. The sector identity has coefficients $72$ and $96$ on $L_4$ and $Q_4$, and subtracts $\mathcal D$. The reference has $Q_4^*=L_4^*+14M$ and zero defect. Hence
$$
F_{\rm CB}-G\ge192M\delta .
$$
For two different local frames, pad to equal register sizes by fixed zero qubits. The two-frame moment is bounded by the arithmetic mean of the diagonal-frame moments. Indeed take the lists of compressed Paulis on the two frames, each multiplied on both sides by $\operatorname{diag}(\sqrt\mu)$. The trace pairing of the two sums of fourth tensor powers, transposing on one side, gives the moment times $D^2$. Frobenius Cauchy-Schwarz gives the geometric mean bound, then the arithmetic mean bound. Complex conjugation of a frame preserves its code distance and skew overlaps. It follows that for positive rank-eight amplitudes
$$
\ell(P_A)+\ell(P_B)\le
\frac{32768}{96M}(F_{\rm CB}-F_2).
$$
Thus every optimizer has both supports in eight-dimensional stabilizer codes. Section 11 of the companion proof also classifies the states inside the codes. Padding may be undone for exact equality. The fixed ancilla signs hold on the entire padded support and therefore belong to the stabilizer group up to sign, by the Pauli expansion of its projector. Factoring them out gives codes in the original registers. The quantitative bound as stated uses the padded registers.

## Consequences of the unrestricted rank-eight comparison

The earlier leakage and code estimates can now use the signed inequality without an external hypothesis. In particular, each maximizing reduced density has pairwise commuting Pauli support. The proof uses the slack in the scalar comparison as well as the determinant correction.

The accompanying [proof and equality cases](Rank-Eight-Proof.md) give a self-contained verification of the order-two theorem of [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf). The file Rank-Eight-Proof.pdf also contains the quantitative comparison, the equality argument and a separate rank-nine result. The rank-nine condition uses amplitudes proportional to a unit eight-vector followed by a positive entry at most $10^{-7}$ times the product of its eight coordinates. General rank nine remains open.

## The two smallest amplitudes at rank nine

Sections 15 to 45 of the [companion proof](Rank-Eight-Proof.md) give a stronger sufficient condition independent of the size of the first seven amplitudes. Let $t$ be the ninth amplitude and $\nu_7$ the eighth, in decreasing order. The ordered state maximizes the order-two moment if $3342t^2\le1907\nu_7^2$. Section 45 proves this uniform bound. The same comparison holds at every last ratio when amplitudes two through eight coincide. There is no gap requirement if each support contains an eight-dimensional stabilizer code. In these cases the maximizing states form one local Clifford orbit up to phase. Arbitrary rank nine is unresolved here.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
