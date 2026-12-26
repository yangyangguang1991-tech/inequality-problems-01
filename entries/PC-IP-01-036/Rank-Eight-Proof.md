# The rank-eight Pauli optimum on arbitrary registers

Yang-Guang Yang

## Scope and attribution

This is an independent derivation and verification of the theorem in [Saturnboots, research preprint, revision c604ee7](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf). Credit for the unrestricted rank-eight argument belongs to that preprint, which reports AI authorship. We use its determinant, incidence and scalar arguments, with the two probes developed from Xiao's rank-seven method. We give a direct fourth-trace calculation of the defect, reconstruct the exterior estimates of Sierant, and include a separate estimate for nine labels. We also classify all equality states through rank eight, including repeated spectra. At rank nine we prove the same orbit description and the ordered value when the smallest squared amplitude is at most 1907/3342 times the next smallest squared amplitude. The result also holds at all last ratios if amplitudes two through eight coincide. We also give tests for other spectra and specified supports. The general case remains open. The value and orbit arguments are analytic. The sign example in Section 37 uses a separate finite calculation.

**Theorem.** For a bipartite pure state on two qubit registers, put $F=2^{-N_{\rm tot}}\sum_W\langle W\rangle^4$ with one Hermitian Pauli string per label on all $N_{\rm tot}$ qubits. If the Schmidt rank is at most eight, the maximum of $F$ over the two local unitaries is attained with the descending Schmidt amplitudes $\mu_i$ on matching computational labels $i=0,\ldots,7$, omitting zeros. Put $p_i=\mu_i^2$, $M=\prod_i\mu_i$ and let $\mathcal P$ consist of four-subsets of these labels with binary sum zero. With zero padding, the maximum is
$$
I+168L_*+1344M,\qquad
I=7\left(\sum_i p_i^2\right)^2-6\sum_i p_i^4,\qquad L_*=\sum_{J\in\mathcal P}\prod_{j\in J}p_j.
$$
This minimizes $-\log_2 F$. Section 11 gives a separate equality theorem for the entire state. It does not distinguish bases that represent the same state.

## 1. Frames and the coordinate value

Adding leading zero qubits preserves $F$ by multiplicativity and extends every allowed operation. We may therefore balance the dimensions at $D=2^n\ge8$. For a label $s=(a,b)$ let $W_s$ translate by $a$ with modulation $(-1)^{b\cdot j}$ at input $j$ and the usual Hermitian unit phase. Write $\epsilon_s=(-1)^{a\cdot b}$ and $\chi_s(t)=(-1)^{[s,t]}$ for the symplectic pairing, so $W_s^\top=\epsilon_s W_s$ and $W_s W_t W_s=\chi_s(t)W_t$. These matrices divided by $\sqrt D$ are orthonormal for the trace product.

For two frames $U,V$ and $R=\operatorname{diag}(\mu_i)$, put $B_s(U)=R^{1/2}U^*W_s U R^{1/2}$. The joint expectation is $\operatorname{tr}(B_s(U)B_t(V)^\top)$. Taking fourth powers and summing pairs the two sums of fourth tensor powers, the second transposed. Cauchy-Schwarz bounds this by the larger squared norm. The bound for a given frame is attained by taking the conjugate frame opposite it, since the transpose signs disappear. Thus we maximize
$$
G=D^{-2}\sum_{s,t}(\operatorname{tr} W_s N W_t N)^4,\qquad N=URU^*,\quad C=N^2.
$$
At the coordinate frame, only equal translations contribute. Modulation orthogonality forces the four starting points to have sum zero. This gives the sum over $x,u,v,w$ of the products of the eight amplitudes at $x+i u+jv+kw$, with binary $i,j,k$. An affine image of dimension zero gives $\sum_i p_i^4$. Each line, plane and three-space occurs respectively $2\cdot7$, $4\cdot7\cdot6$ and $8\cdot7\cdot6\cdot4$ times by counting surjections and origins. A line gives $p_i^2p_j^2$, a plane gives its probability product, and only the first eight labels (an affine three-space) can contribute $M$. This proves the displayed value, also attainable before padding.

## 2. The exterior frame and a direct trace identity

Wedges of increasing orthonormal vectors have unit norm. Inner products are conjugate linear on the left. Put
$$
m=D/2,\quad \eta=4/D,\quad
\Pi=D^{-2}\sum_s\Lambda^4 W_s,\quad H=\Pi/\eta,\quad
x_J=\langle u_J,H u_J\rangle.
$$
Fourth powers cancel the phases, so $\Pi$ is the invariant projector. Modulation removes nonplanes. Translation maps each plane to every parallel plane four times, with positive sign. Indeed sorting by binary pivot bits on a flat, translation changes their values by a fixed exclusive-or, an even permutation on four points. Thus $H=FF^*$ where, locally, $F$ denotes the map with columns $\omega_L=\sum_{A\parallel L}e_A$ for binary two-dimensional directions $L$.

For skew $S$ put $b(S)=\sum_{i<j} S_{ij}e_i\wedge e_j$ and $\phi(S)=b(S)\wedge b(S)/2$. For $\epsilon_s=-1$, the vectors $E_s=b(W_s)/\sqrt m$ form an orthonormal basis. On these vectors $\Lambda^2 W_t$ acts by $\epsilon_t\chi_s(t)$. Let $\Delta$ have adjoint the wedge product divided by $\sqrt6$ on two copies of the second exterior power. Its six ordered splittings make it isometric. The invariants of the paired action span exactly the $E_s\otimes E_s$. Compressing their projector by $\Delta$ gives
$$
H=\frac1{3m}\sum_{\epsilon_s=-1}|\phi(W_s)\rangle\langle\phi(W_s)| .
$$
Conversely, $P=\Delta\Pi\Delta^*$ on these equal pairs has entries $2\langle\phi(W_s),\phi(W_t)\rangle/(3m^2)$. In fact
$$
8\langle\phi(S),\phi(T)\rangle=(\operatorname{tr} S^*T)^2-2\operatorname{tr}((S^*T)^2).
$$
To verify this, antisymmetrize $S_{ij}S_{kl}$ into $S_{ij}S_{kl}-S_{ik}S_{jl}+S_{il}S_{jk}$. Pair with the corresponding expression for $T$, summing over all four indices and dividing by $24$. The three equal pairings give the trace square and the six cross pairings give the negative second trace, each before division. Consequently $\chi_s(t)=m\delta_{st}-3mP_{st}$ for skew labels.

For Hermitian $K$ on the second exterior power use the real orthogonal projection
$$
(\mathcal B K)_{st}=(K_{st}-\chi_s(t)\overline{K_{st}})/2
$$
in this basis. Use $[f]=m^{-1}\sum_{\epsilon_s=-1} f(s)$, a scaled sum. For each frame edge $e=ij$ put $P_e(s)=|u_i^*W_s\bar u_j|^2=m|\langle E_s,u_e\rangle|^2$, so $[P_e]=1$. Let $K=\sum_e h_e|u_e\rangle\langle u_e|$ for real weights and $S_h=\sum h_eP_e$. Then
$$
2\|\mathcal B K\|_2^2=\sum_e h_e^2+\sum_{e\cap f=\varnothing}h_eh_f x_{e\cup f}-[S_h^2]. \tag{A}
$$
Here the norm is Hilbert-Schmidt and pairs are ordered. Indeed subtract $\sum_{st}\chi_s(t)K_{st}^2$ from $\operatorname{tr}K^2$. The diagonal part subtracts $m\sum K_{ss}^2=[S_h^2]$. The remainder adds $3m\operatorname{tr}(P(K\otimes K))$, giving the middle term by the factor $\eta/6$ on disjoint pairs.

### A fourth moment without a mixed-sector assumption

For Hermitian $B$ put $b_s=\operatorname{tr} B W_s$, $T_B=\operatorname{tr} B^2$, $V_B=\operatorname{tr} B^4$ and
$$
J(B,B)=D^{-2}\sum_{[s,t]=1} b_s^2 b_t^2,\qquad Y_B=\mathcal B(\Lambda^2 B).
$$
Write $\mathcal A$ for the orthogonal filter retaining anticommuting Pauli pairs. Then $J(B,B)=\|\mathcal A(B\otimes B)\|_2^2$, and its filtered operator restricted to the skew subspace equals $Y_B$. Indeed the unfiltered entry is $\operatorname{tr}(W_s B W_t B^\top)/D$. In its Pauli expansion the word $s,i,t,j$ has zero trace unless the labels sum to zero. Reversal then multiplies its trace by $\chi_s(t)\chi_i(j)$, by commuting the factors and using the zero sum. The transpose signs are real. The filter follows, also by polarization for symmetric sums.

Choose the eigenframe of $B$ with $h_{ij}=\lambda_i\lambda_j$ for its real eigenvalues. The transform
$$
z_s=\operatorname{tr}(B W_s\bar B W_s)=D^{-1}\sum_t \epsilon_t\chi_s(t)b_t^2
$$
is $2S_h(s)$ on skew labels. Character orthogonality gives $\sum z_s^2=\sum b_s^4$. Using $\sum_s\epsilon_s\chi_s(t)=D\epsilon_t$ (sum over the modulation first), we get $\sum\epsilon_s z_s^2=D(T_B^2-2J(B,B))$. Subtraction and (A) give, for either sign of the eigenvalues,
$$
D^{-1}\sum b_s^4=3T_B^2-2V_B+24\operatorname{tr}(H\Lambda^4 B)-2J(B,B)-8\|Y_B\|_2^2.\tag{B}
$$
Indeed $4[S_h^2]=D^{-1}\sum b_s^4-T_B^2+2J(B,B)$, and each four-set occurs six times in (A).

Now set $Z_s=N W_s N$, $C_s=W_s C W_s$, $c_s=\operatorname{tr} C W_s$. The sum of $(\operatorname{tr} Z_s^2)^2$ equals $\sum c_s^4$ by the character transform of $\operatorname{tr} C C_s$. Expanding the two copies of $C_s$ in the fourth trace gives
$$
D^{-1}\sum_s\operatorname{tr} Z_s^4
=D^{-1}\sum_i c_i^2\operatorname{tr}(C W_i C W_i)=T_C^2-2J(C,C).
$$
Write $A=\Lambda^4 N$, $L=\operatorname{tr}(H A^2)$ and $Q=\operatorname{tr}(H A H A)$. Since $D^{-1}\sum_s\Lambda^4 W_s=4H$, applying (B) first to $Z_s$ and then to $C$ yields
$$
G=I+72L+96Q-\mathcal D,\qquad
\mathcal D=2J(C,C)+24\|Y_C\|_2^2+D^{-1}\sum_s(2J(Z_s,Z_s)+8\|Y_{Z_s}\|_2^2).
$$
Here $I=7T_C^2-6V_C$. This proves the defect bound used in equation (10) of the preprint, including its normalization.


## 3. Exterior estimates with complex frames

Here we reconstruct the antisymmetric estimates from [Sierant, Appendix C](https://arxiv.org/pdf/2609.13106v2). Let $c_x$ mean left wedge multiplication, $a_x=c_x^*$, $n_x=c_xa_x$ and $\iota_x=a_{\bar x}$. The last map depends linearly on $x$. Write $z$ for a coordinate vector when summing over coordinates. The map $D_0:z\otimes e_L\mapsto a_z\omega_L$ is a signed permutation onto the triple basis. Three points force both the plane and its missing point. Therefore $F^*n_xF=1$ for unit $x$, by expansion in coordinates. Also $\sum_j\|F^*c_{u_j}\theta\|^2=\|\theta\|^2$ for every three-form and full orthonormal basis, by applying $D_0^*$ and changing basis. In particular
$$
\sum_{J\supset T}x_J\le1\quad (|T|=3),\qquad \Pi n_x\Pi=\eta\Pi.
$$
The compression of $H$ to wedges containing $x$ is contractive, since $\|n_xF\|=1$. So is the compression to fourth wedges of any subspace of dimension at most seven. In dimension eight this follows from $F^*(1-n_x)F=1$ with $x$ normal to that subspace. For larger $D$ sum $1-H_{\mathcal H}$ on all coordinate affine hyperplanes $\mathcal H$, extending the operators by zero. The sum is $(D/8-1)(1-H)$. A nonplane diagonal and a parallel distinct pair both span an affine three-space, contained in exactly $D/8-1$ hyperplanes. Plane diagonals vanish. The increasing binary coordinatization of a hyperplane uses its pivot bits. Orthogonal projection into any hyperplane preserves the upper bound seven on the dimension of the supporting subspace. Induction proves the claim.

### Exchange and the six-label estimate

For $p=x\wedge y$ write $b_p=\iota_y\iota_x$ and extend linearly. On the columns of $F$ we have
$$
\langle b_p Fw,b_q Fv\rangle=\langle b_{\bar q}Fw,b_{\bar p}Fv\rangle .
$$
It suffices to check coordinate edges. If distinct edges have a common complementary edge after contraction, all three are parallel lines in a three-space. Its fourth parallel line is the common complement when the two contracting edges are exchanged. The sign is unchanged. To see this, in the ordered eight-point space the shuffle joining either pair of parallel planes has even parity. The sum of the four positions (numbered from zero) in a plane is even because each pivot bit is constant or balanced. Subtracting $0+1+2+3$ preserves parity. Comparing the two plane splittings now gives the same product of edge shuffle signs, as two-forms commute. This also proves simultaneous vanishing.

Fix $x$, an orthonormal basis $r_i$ of $x^\perp$, alternating column coefficients $w_{ij}$ and $\phi_{ij}=a_x Fw_{ij}$. Use $a_I=a_{r_j}a_{r_i}$ on an edge $I=ij$, $i<j$. The relation $a_u c_v+c_v a_u=\langle u,v\rangle$ gives
$$
\begin{aligned}
\left\|\sum_{i<j}c_{r_i}c_{r_j}\phi_{ij}\right\|^2
&=\sum_{i<j}\|w_{ij}\|^2-\sum_i\left\|\sum_j\iota_{r_j}\iota_x Fw_{ij}\right\|^2\\
&\quad+\sum_{I,J}\langle a_J\phi_I,a_I\phi_J\rangle .
\end{aligned}
$$
Indeed the double delta terms give the first sum by occupation. The four single delta terms, in the ordered sum divided by four, combine to minus $\sum_{i,j,k}\langle a_{r_k}\phi_{ij},a_{r_j}\phi_{ik}\rangle$. Exchange converts it into the indicated square. The last sum is bounded by $\sum_{i<j}\|w_{ij}\|^2$. Apply the isometry $D_0^*c_x$ to the edge factor of $\sum r_I\otimes w_I$, then take the expectation of the swap between its two column factors. Its coordinate $z$ uses $F^*c_z c_x r_I$, whose pairing with $w_J$ is $-\langle z,a_I\phi_J\rangle$. This gives exactly the last sum. Applying the adjoint of the map inside the squared norm to the volume of five other orthonormal vectors proves
$$
\sum_{i\in J\subset Z}x_J\le2\qquad(|Z|=6,\ x=u_i).
$$

### Transport and the five-label estimate

For orthonormal $x,y$ now set $R=(x,y)^\perp$ with basis $r_i$. Decompose
$$
Fw=\theta_0+x\wedge A_xw+y\wedge A_yw+x\wedge y\wedge A_2w
$$
with coefficients on $R$. Write $Q_2=A_2^*A_2$, $L_2=\iota_y\iota_x F$,
$$
C_2(w)=\sum_i c_{r_i}A_2w_i,\qquad
G_x(w)=\sum_i\iota_{r_i}\iota_x Fw_i,\qquad M_2=C_2 C_2^* .
$$
Occupation and polarization give $A_x^*A_x=A_y^*A_y=1-Q_2$ and $A_x^*A_y=0$. Exchange on the pairs $x,r_i$ and $x,y$ gives $A_x^*C_2=L_2^*G_x$, and likewise for $y$. Exchange also gives $L_2^*L_2=Q_2$. Expanding just one creation on each side and exchanging as above gives
$$
\left\|a_x\sum_i c_{r_i}Fw_i\right\|^2=\sum_i\|w_i\|^2-\|G_x(w)\|^2.
$$
A further contraction by $a_y$ gives $M_2\le1$.

To obtain $G_x C_2^*=L_2 A_x^*$, let $R_0=\sum_z a_z H a_z$ on five-forms. Its entry from $S$ to $T$ is the sign of $e_S\wedge e_T$ in the increasing volume if their disjoint union is an affine three-space and zero otherwise. Indeed $z$ must complete $T$ to a plane parallel to $S\setminus\{z\}$. This is unique, and the sign follows from the even plane shuffle above. Hence $\iota_x R_0 c_x=0$ by alternation in the two linear slots. Moving the last annihilation to the left through the two creations yields
$$
\sum_z a_z\iota_x H c_x c_y a_z
=\iota_y\iota_x H c_x-\iota_x\iota_x H c_y-\iota_x R_0 c_x c_y
=\iota_y\iota_x H c_x.
$$
In changing to the basis $x,y,r_i$ the first $a_z$ becomes $\iota_{r_i}$ and the last becomes $a_{r_i}$ in the surviving terms on $\Lambda^3 R$. This proves the intertwining. Swapping $x,y$ introduces two cancelling signs for the other intertwining. Thus $M_2 A_x=A_xQ_2$ and $M_2 A_y=A_yQ_2$.

The map $B:r\otimes w\mapsto a_y a_x(r\wedge Fw)$ has three columns of operators $A_y,-A_x,C_2$. Consequently $BB^*$ acts as the identity on the sum of the two ranges of $A_x,A_y$ and as $M_2\le1$ on its orthogonal complement. Apply $B^*$ to the volume of three more orthonormal vectors. Its squared norm is the sum over the five choices of which vector to remove from the full volume. We have proved
$$
\sum_{J\subset Y}x_J\le1\qquad(|Y|=5).
$$

## 4. The opposite-edge correction

For a complex skew matrix of rank at most eight, unitary congruence gives $b(S)=\sum_{i=1}^4 s_i f_{2i-1}\wedge f_{2i}$ with $s_i\ge0$. Indeed $x\mapsto S\bar x$ squares to $-SS^*$ and on a positive eigenspace becomes antiunitary with square minus one after division by the singular value. Successive orthogonal pairs give the representation.

The six terms in $\phi(S)$ correspond to the edges of a tetrahedron with weights $b_{ij}=s_i s_j$. Choose one edge from each opposite pair, proportionally to the two weights, giving it their sum. Ties at zero are immaterial. The resulting vector has mean $\phi(S)$. Each selection is a star or triangle, hence shares a fixed leg or lies in six dimensions. Both compressions in Section 3 apply. Convexity gives
$$
\|F^*\phi(S)\|^2\le\sum_{\{e,e'\}}(b_e+b_{e'})^2
=\|\phi(S)\|^2+6\prod_i s_i.
$$
For $S=N W_t N^\top$ and skew $t$, $\phi(S)=A\phi(W_t)$. The product is $M|\operatorname{Pf} T_t|$ by the fourth divided wedge power of the two-form, where $T_t=U^*W_t\bar U$. The four paired singular values of $T_t$ are at most one. Thus $|\operatorname{Pf} T_t|\le z_t^2$ with $z_t=\|T_t\|_2^2/8\le1$. Since $[z]=28/4=7$ by the edge sums, the skew frame formula gives
$$
Q\le L+14M-2M[z(1-z)] .
$$
It remains to prove $\mathcal D\ge168E$ with $E=L-L_*$. Only this last comparison requires the ordered probabilities.


## 5. Two probes and the signed reduction

Write the probabilities minus $\ell=p_7$ as
$$
(a+H_1,a+H_2,a+H_3,a,b,c,d,0),\qquad
(H_1,H_2,H_3)=(h+k+q,k+q,q).
$$
All gaps are nonnegative and $a\ge b\ge c\ge d$. Define
$$
g=hq,\quad \Delta=k(h+k+q),\quad w=b(c-d),\quad
R=k^2(k^2+(h^2+q^2)/2).
$$
In this section $\Delta$ is a scalar. All Pauli quantities use the original probabilities. Write $F_i$ for the projector on the first $i$ frame vectors. Project the edge projector of $01$ by $\mathcal B$ to obtain $u'$, and the sum for $01,02$ to obtain $u$. Put $P'=P_{01}$, $P=P'+P_{02}$. We have $0\le P'\le P\le1$ by row norms. By (A),
$$
\kappa'=2\|u'\|_2^2=[P'(1-P')],\quad
\kappa=2\|u\|_2^2=[P(1-P)],\quad
\rho=2\langle u,u'\rangle=[P'(1-P)].
$$

### Anticommuting contribution

Extend $J$ to different arguments by using their respective squared coefficients. Its commutator formula is
$$
J(A,B)=(4D)^{-1}\sum_s(\operatorname{tr} A W_s)^2\|[B,W_s]\|_2^2 .
$$
Indeed each anticommuting term doubles in modulus. In the eigenbasis each squared difference dominates the sum of squares of intervening gaps. Applying this to each slot gives $J(C,C)\ge\sum_{i,j\le3}d_i^2 d_j^2 J_{ij}$, where $(d_1,d_2,d_3)=(h,k,q)$ and $J_{ij}=J(F_i,F_j)$.

The sum of the filtered tensors of $F_1,F_3$ in both orders restricts to $u$ by polarization. Their inner product is at most $\sqrt{J_{11}J_{33}}$ by regrouping the coefficients at each ordered pair and using Cauchy-Schwarz. Thus $\kappa\le4(J_{13}+\sqrt{J_{11}J_{33}})$. The terms with just indices one and three in $2J(C,C)$ pay for $g^2\kappa$ by the arithmetic-geometric mean. Also $J_{22}\ge\kappa'/2$ by restriction.

For an odd-rank projector $B$ let $\lambda_B(W)=\operatorname{tr}(B-BWBW)$. For anticommuting $U,V$ one has $\lambda_B(U)+\lambda_B(V)\ge1$. Average over conjugations by $1,U,V,iUV$. The average is a positive contraction with even eigenvalue multiplicities since $V$ exchanges the two $U$ signs. Its squared norm drops by at least $1/2$ at fixed odd trace, by filling pairs up to one. This averaging is an orthogonal projection, so the drop is the sum of the three leakages divided by four. The last leakage is at most the first two combined since $\lambda_B(W_s)=2D^{-1}\sum_{[s,t]=1}(\operatorname{tr} B W_t)^2$. Insert the odd-rank inequality for $F_j$ in $J_{22}$ and use $\lambda_{F_2}\le2$ to obtain $J_{22}\le4J_{2j}$ for $j=1,3$. Thus the remaining terms contribute at least $(2k^4+k^2(h^2+q^2))J_{22}$. In all,
$$
2J(C,C)\ge g^2\kappa+R\kappa'. \tag{C}
$$

### Matching by prefixes

Let $S_C=\sum_{i<j}p_i p_j P_{ij}$, $S_6=\sum_{i<j<6}P_{ij}$, and $m_0=p_0p_1+p_2p_3+p_4p_5+p_6p_7$. Pointwise,
$$
S_C\le m_0-\Delta(1-P')-g(1-P)-w(3-S_6).
$$
To see this take sums $R_{ij}$ in the first $i$ rows and $j$ columns of the symmetric edge matrix with zero diagonal, $i\le j$. They are at most $i$, improved on the diagonal to $2\lfloor i/2\rfloor$ by the even rank of the skew compression. Adjacent pairing attains all bounds. Expanding in the gaps $p_{i-1}-p_i$, $p_8=0$, gives coefficients $R_{ij}$ off the diagonal and $R_{ii}/2$ on it. The deficits at $12,22,23$ in this prefix notation are at least $1-P'$ because $R_{23}\le P'+1$. At $13$ the deficit is $1-P$. At $56,66,67$ it is at least $3-S_6$, since nested consecutive sums are the sum of both internal edge masses. The corresponding gap products give exactly the three coefficients above.

Let $x_J^*$ indicate the reference planes. For $i=1,2$ put
$$
U_i=\sum_{J\supset\{0,i\}}(x_J-x_J^*)\prod_{j\in J\setminus\{0,i\}}p_j,\qquad U=U_1+U_2 .
$$
The reference matching scores including the fixed edges are $m_0$ and $m_0-\Delta-w$. Polarizing (A) and applying the prefix bound yields
$$
\begin{aligned}
2\langle u',Y_C\rangle&=U_1+m_0-[P'S_C]\ge U_1+\Delta\kappa',\\
2\langle u,Y_C\rangle&=U+2m_0-\Delta-w-[PS_C]\\
&\ge U+g\kappa+\Delta\rho-w([PS_6]-5).
\end{aligned}
$$
Here $[P]=2$, $[P']=1$. We prove $[PS_6]\le5+17\kappa$ below. Set $s=(g-17w)_+$. Subtract the nonnegative square $\|Y_C-su-\Delta u'\|_2^2$ from $\|Y_C\|_2^2$. The cross term in $\rho$ cancels. Combining with (C) gives
$$
\mathcal D\ge24(sU+\Delta U_1)+(12\Delta^2+R)\kappa'+(g^2+12s^2)\kappa .\tag{D}
$$

## 6. Incidences after removing one label

Only in $7E-sU-\Delta U_1$ do we subtract $\ell$. For each proper subset $T$ retained in the expansion of a four-set, the coefficient of $\ell^{4-|T|}$ before multiplying the mass difference is
$$
7\prod_{i\in T}t_i-\sum_{e\subseteq T,\ e=01,02}\lambda_e\prod_{i\in T\setminus e}t_i,
\quad t_i=p_i-\ell,\quad(\lambda_{01},\lambda_{02})=(s+\Delta,s).
$$
It is nonnegative since $s\le g\le t_0 t_2$ and $\Delta\le t_0t_1$. The total mass extending $T$ is at most $14,7,3,1$ respectively for sizes zero through three by counting triples. The reference attains these, so all terms involving $\ell$ may be discarded for an upper bound. The remaining terms use $S=\{0,\ldots,6\}$ only.

Let $T,T_i,V_{ij}$ now denote total four-set mass in $S$, mass through $i$, and mass through $i,j$. Their reference values are $7,4,2$ by deleting the planes through label seven. Put
$$
D_*=7-T,\quad d_i=4-T_i,\quad v=V_{01}-2,\quad n_0=v+V_{02}-2,\quad
V=v_+,\quad W=\max(n_0,V/2).
$$
We need
$$
d_i\ge W\ (i=0,1,2),\qquad n_0\le1/2,\qquad D_*\ge V+2W .
$$
Indeed $T_i-V_{ij}\le2$ by the six-label estimate. Summing in $j$ gives $T_i\le4$ as $\sum_{j\ne i}V_{ij}=3T_i$. Omitting one index gives $d_0,d_1\ge v/2$. Omitting both 1 and 2 gives $d_0\ge n_0$, and $T_0\ge V_{01}+V_{02}-1$ gives $n_0\le1/2$. The sum of three pair masses on a triple is at most six. Sum the five-label bound over the six extensions by two labels. A four-set meeting the triple twice is counted once, one meeting it three times is counted three times. Therefore $n_0\le2-V_{12}\le\min(d_1,d_2)$ and $v\le4-V_{02}-V_{12}\le2d_2$. Applying the five-label bound off $i,j$ gives $D_*\ge d_i+d_j+V_{ij}-2$. Use $01$ for $v\ge0$, $02$ for $v<0<n_0$, and otherwise sum $T_i\le4$.

Expand in the three increments $H_i$ from the base $(a,a,a,a,b,c,d)$, holding $s,\Delta$ fixed. The constant and linear terms of $7E$ are at most
$$
-7bcd\{aD_*+(H_1+H_2+H_3)W\}.
$$
Indeed include the first four labels and choose the last three independently with probabilities $b/a,c/a,d/a$ (zero base is immediate by continuity). Total mass times $a^4$ in expectation is the constant part before comparison, and mass through the incremented label times $a^3$ gives the linear coefficient. For sizes four to seven the reference attains the bounds $1,1,3,7$ and respectively $1,1,2,4$ through that label. The six-label total follows by summing the six individual bounds. Keep just the deficits when all labels are chosen.

Let $B_e$ be the mass difference through edge $e$ weighted by the product of the two remaining base entries. The pair terms of the signed expression are
$$
6\Delta B_{01}+(7g-s)(B_{01}+B_{02})+7H_2 H_3(B_{01}+B_{02}+B_{12}).
$$
This uses $H_1(H_2-H_3)=\Delta$ and $(H_1-H_2)H_3=g$. The triple coefficient $7H_1H_2H_3-(s+\Delta)H_3-sH_2$ is nonnegative since $s\le H_1H_3$ and $\Delta\le H_1H_2$. Its contribution is nonpositive by maximal reference completion of $012$ at weight $a$.

For the first $r=1,2,3$ edges in order $01,02,12$, sum the completion graphs on the respective remaining lists $(a,a,b,c,d)$. Let $A_j$ count internal mass on the first $j$ positions, $R_{ij}$ oriented mass from the first $i$ to the first $j$. The coefficients in gaps $a-b,b-c,c-d,d$ are $A_j$ and $R_{ij}$ for $2\le i<j\le5$ (diagonal indices $2$ through $5$). Consecutive prefixes give $R_{j,j+1}=A_j+A_{j+1}$. By degrees $A_2\le r$, $R_{2j}\le2r$ and $R_{35}\le3r$. The five-label bound gives $A_3\le r$. For $A_4$ the bounds are $2,3,4$. Use degrees for one edge, mass through zero plus the common triple for two edges, and for three edges sum over the three five-sets containing $012$ within the first six, adding the common triple once. All these bounds are attained by the reference with extra pairs $45,46,56$ respectively when available. Finally $A_5$ is $2+v,4+n_0$ or at most six. For $R_{45}$ use degrees for one edge and consecutive prefixes for the others, giving $4,7+n_0,10$ against reference $4,7,10$. Hence the three cumulative weighted differences are at most $d^2 v,cd n_0,0$, retaining the sign of each excess. We conclude
$$
\begin{aligned}
7E-sU-\Delta U_1\le{}&6\Delta d^2 V+(7g-s)cd W\\
 &-7bcd\{a(V+2W)+(h+2k+3q)W\}. \tag{E}
\end{aligned}
$$


## 7. Control of a single probe

For a five-space $Y$ with orthonormal basis $y_i$ define
$$
\mathcal V(\alpha;Y)=\sum_{i<j}\|F^*(\alpha\wedge y_i\wedge y_j)\|^2
=\langle\alpha,M_Y\alpha\rangle,\qquad L_Y=2-M_Y.
$$
Triple completion on $\alpha\wedge y_i$ gives $0\le M_Y\le5/2$ by double counting, hence $\|L_Y-3/4\|_{\rm op}\le5/4$. The mass $V_{ij}$ is $\mathcal V$ at the fixed pair with the five remaining vectors.

For any fixed pair, complete to a basis and weight each complementary edge by the corresponding $x_J$. Its degrees are one. A skew Pauli in this basis under unitary congruence has blocks
$$
\begin{pmatrix}tJ&B\\-B^\top&Z\end{pmatrix},\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$
The matrix of Pfaffians containing the pair is $tZ-B^\top J B$. For $t\ne0$ this is $t$ times the Schur complement, whose inverse is a compression of a unitary. Thus a unit kernel vector of any principal five-block has squared image at least $|t|^2$ across the cut, trivially also for $t=0$. Summing via the skew frame gives cut mass at least $1/3$ because $[|t|^2]=1$. Hence $V_{ij}\le7/3$.

### A fixed stabilizer leg

The form $L_Y$ is nonnegative on $s\wedge\mathbb C^D$ for a stabilizer vector $s$, meaning a common eigenvector of $n$ independent commuting Paulis. Clifford changes preserve $H$ by permutation up to fourth roots of unity. They reduce such a vector to the first coordinate. Indeed one-qubit Pauli axis changes followed by controlled additions reduce one nonzero generator to a single $Z$. Clear its position in the other generators and iterate, then flip signs using translations. The same argument for fewer generators gives parallel coordinate subspaces.

Take a unit wedge $s\wedge y$. We may project $Y$ off its two legs and enlarge the image to dimension five. The map on pairs is contractive, so the score can only increase. With $s=e_0$, planes through zero correspond to triples of distinct nonzero labels adding to zero, each used in just one column. For $Y_5=Y$, $Y_6=Y\oplus\mathbb C y$ sample a coordinate subset using the squared minors of its unit volume $\Omega_j$. The probability of containing a triple is the corresponding projection minor by Cauchy-Binet, or by contracting the volume by that triple. The difference of the expected triple counts $T_6,T_5$ is $\mathcal V(s\wedge y;Y)$ by splitting the third exterior power into triples using $y$ and triples avoiding it. Adding one label creates at most two triples because the old labels pair disjointly. Thus the part of $y\wedge\Omega_5$ having $T_6\ge k+2$ uses only $T_5\ge k$. Creation is contractive. Summing the resulting probability inequalities for $k\ge1$ proves the score is at most two.

### Rounding to a two-dimensional code

For a joint two-dimensional eigenspace of $n-1$ independent commuting Paulis, take a stabilizer basis $s_0,s_1$. Expand a unit simple two-form up to phase as
$$
\alpha=c_0s_0\wedge s_1+\eta_0+\eta_1+\zeta,
$$
where $\eta_i$ has leg $s_i$ and one outside, and $\zeta$ has both outside. Principal angles give $z=\|\zeta\|\le e=1-c_0$ since the product of sines plus the product of cosines is at most one. Write $b_i^2=\langle\eta_i,L_Y\eta_i\rangle$. The first three diagonal terms and the two cross terms with the first wedge are at least $-2b_0 b_1$ by positivity on each shared leg and completion of a square. Moreover
$$
b_0b_1-\Re\langle\eta_0,L_Y\eta_1\rangle
\le b_0b_1+\prod_{i=0,1}\sqrt{2\|\eta_i\|^2-b_i^2}\le2\|\eta_0\|\|\eta_1\|.
$$
Use positivity of $M_Y$ and then Cauchy-Schwarz. Centering $L_Y$ bounds the remaining cross term by $5z/2$. Hence for $e\le1/10$,
$$
\mathcal V(\alpha;Y)-2\le 2(1-c_0^2-z^2)+5z/2+z^2/2\le(13e-7e^2)/2.
$$

Take $\alpha=u_{01}$. We claim $V\le21\kappa'/10$. The cut bound suffices for $\kappa'\ge4/25$. Otherwise, for skew $a,b,c$,
$$
[a+b,a+c]=1\quad\Longrightarrow\quad P'(a)+P'(b)+P'(c)\le2 .
$$
Up to phases the three vectors are $z,W_{a+b}z,W_{a+c}z$ with $z=W_a\bar u_1$. Their Gram matrix minus the identity has two real and one imaginary upper entries, hence trace and determinant zero. Positivity of the Gram matrix bounds its largest eigenvalue by two. Project onto $u_0$.

Choose a maximizer $a_0$, where $P'\ge1-\kappa'$ by averaging with weights $P'$. Differences from $a_0$ of labels with $P'>(1+\kappa')/2$ therefore span an isotropic space $U$. On $U$ the sign ratio $\epsilon_{a_0+u}/\epsilon_{a_0}$ is a character equal to one on the generators. The coset is all skew, of size at most $m$. Indeed an isotropic space has size at most $D$, and at size $D$ the sum of signs would be $-D$ on this coset and zero on all others by nondegeneracy, contradicting the sum $D$. Low labels have scaled mass at most $2\kappa'/(1-\kappa')<8/21$. Thus more than $m/2$ labels are high, forcing coset size $m$.

The eigenspaces of $U$ have dimension two. Each antiunitary $W_a$ followed on its right by conjugation, for $a$ in the coset, preserves each eigenspace since $\epsilon_u\chi_a(u)=1$, and squares to minus one. Its matrix in each block under congruence is skew unitary. Hence the coset vectors $E_a$ form a basis of the direct sum of the $m$ volume lines with modulus $1/\sqrt m$ in each. If $g_i$ are the coordinates of $\alpha$ on those lines, $\sum |g_i|\le1$ by the bound on each projected determinant and Cauchy-Schwarz. Put $l=1-\sum |g_i|^2$, the scaled mass outside. Then $l<8/21$, $c_0=\max|g_i|\ge1-l$ and $1-l\le c_0^2+(1-c_0)^2$. Inside, $P'\ge(2c_0-1)^2\ge1-2l$. Outside, each skew $b$ admits $u\in U$ with $[b+a_0,u]=1$, since otherwise adjoining $b+a_0$ gives an all-skew coset of size $D$. Average the triple inequality on $b,a,a+u$ over the coset to obtain $P'(b)\le2l$.

Missing mass inside equals mass outside, so $\kappa'\ge2l(1-2l)$. Concavity excludes $[1/10,8/21]$ by the endpoint values. Thus $2c_0 e\le l<1/10$, whence $e<3/50$ and $\kappa'\ge16 c_0 e/5$. Since $(13-7e)/2\le(21/10)(16/5)(1-e)$ on that interval, the claim follows.

## 8. Fourier concentration of the shared probe

We need $[PS_6]\le5+17\kappa$ and $\max(V,W)\le128\kappa/15$. For $\kappa\ge1/17$ use $S_6\le3$, $[P]=2$, $V\le1/3$, $W\le1/2$. Otherwise write $x=u_0$, $X=|x\rangle\langle x|$, and use $B$ for the projector onto $u_1,u_2$. Put
$$
r_s=\operatorname{tr} XW_s,\quad t_s=\operatorname{tr} BW_s,\quad B_s=\|BW_s x\|^2,
\quad D_0=D^{-1}\sum_s t_s^2(1-r_s^2).
$$
The identity $D^{-1}\sum_s\chi_a(s)r_s^2=r_a^2$ follows by expanding $\operatorname{tr} X W_a X W_a$. Consequently
$$
D_0=D^{-1}\sum_s r_s^2(2-\operatorname{tr} BW_s BW_s),\qquad
\kappa=D_0+D^{-1}\sum_s r_s t_s B_s .
$$
For the second identity extend $P(a)=\operatorname{tr}(BW_a\bar XW_a)$ to all labels. Its transform coefficients are $\epsilon_s r_s t_s$. Sum its square with weights one and $\epsilon_a$ as in (B), using $B_s=D^{-1}\sum_t\chi_s(t)r_t t_t$ in the signed sum. Subtract and use $[P]=2$.

For one label put $r=|r_s|$, $t=|t_s|$, $b=B_s$, $a=1-r^2-b$, $l=2-\operatorname{tr} BW_s BW_s-b$. These last two quantities are nonnegative leakages from the three-space. Write $D_s=t^2(b+a)+r^2(b+l)$, so $\sum D_s=2DD_0$. When $r_s t_s<0$, the compression has trace of modulus $|t-r|$ and squared norm $3-a-l$. For three numbers in $[-1,1]$ of sum $z$ with $|z|\le1$, the largest square sum is $2+z^2$ by convexity. Thus $a+l\ge(1-(t-r)^2)_+$. We obtain
$$
2rtb\le4D_s/5,\qquad 2rtb\le D_s/\sqrt2\quad(r^2\le1/2).
$$
For $t\le2r$, $a+l\ge1-r^2\ge b$, so the denominator after factoring out $b$ is at least $r^2+t^2+\min(r^2,t^2)$, giving ratio at most $1/\sqrt2$ by the arithmetic-geometric mean. For $t/r=z\ge2$ the basic ratio $2z/(1+z^2)$ is at most $4/5$, and at most $1/\sqrt2$ from $1+\sqrt2$ onward. Between these thresholds when $r^2\le1/2$, $a+l\ge(2-(z-1)^2)b$ since $b\le1-r^2$. This gives ratio at most $z/(1+z)\le1/\sqrt2$.

Extend the commuting labels with $r_s^2>1/2$ to a maximal isotropic group $G$ (anticommuting expectations have squared sum at most one by squaring a linear combination). In its eigenbasis let $Q'$ select the two largest diagonals of $B$, $e=2-\operatorname{tr} BQ'$. Their sum dominates the sum of squared diagonals by the box constraint and trace two. Thus $e\le D^{-1}\sum_{s\notin G}t_s^2$ by diagonal Parseval. Outside $G$, $D_s\ge t_s^2/2$. The preceding bounds yield
$$
D_0\ge e/2,\qquad
\kappa\ge D_0/5+(4/5-1/\sqrt2)e/4\ge D_0/5+9e/400.
$$
Therefore $e<400/833<49/100$ and $D_0<5/17-9e/80<(1-e)^2$ by checking the decreasing difference at $49/100$.

Choose group signs by multiplying independent generators. On the index-two subgroup $H_0$ where the two chosen characters agree, $|t_s|\ge2(1-e)$. Its character spaces are pairs. Let $Q$ be a block maximizing $\langle x,Qx\rangle=1-f$. Parseval on this group gives mean $r_s^2$ equal to the sum of squared block probabilities, at most $1-f$. Thus $D_0\ge2(1-e)^2 f$, so $f<1/2$. The blocks $Q,Q'$ differ because $e+f<1$ and $X+B$ is a projection.

On $H_0$ use the sharper bound $(1-f)^2+f^2$ on that mean. Outside $H_0^\perp$ the Pauli sends $Q$ to an orthogonal block, so $|r_s|\le2\sqrt{f(1-f)}$ by splitting $x,W_s x$ at $Q$ and using $\|Q W_s x\|^2\le f$. The scaled sum of $t_s^2$ there is the squared off-block norm by orthogonality. It is at least $2\operatorname{tr}(Q'B(1-Q')B)\ge2e(1-e)$, since the two eigenvalue shortfalls on $Q'$ sum to $e$. The two disjoint contributions give
$$
D_0\ge2e(1-e)(1-2f)^2+4(1-e)^2 f(1-f).
$$
This averages $2e(1-e)$ and $(1-e)^2$. Hence $e\ge1/3$ is impossible, and comparison at $1/6$ with $5/17-9e/80$ gives $e<1/6$. The second term now forces $f(1-f)<9/85$, so $f<1/8$. Put $E_0=e+2f<5/12$. Factor out $(1-e)(1-2f)\ge1-E_0$ using $1-f\ge1-2f$ in the second term. Then
$$
D_0\ge2(1-E_0)(E_0-4ef)\ge2E_0(1-E_0)(1-E_0/2).
$$
The final function increases up to $5/12$ and exceeds $5/17$ at $1/4$, proving $E_0<1/4$.


## 9. Four-dimensional leakage and local counting

Write $D_4=Q+Q'$, $f_o=\|(1-D_4)x\|^2$, $e_o=\operatorname{tr}(B(1-D_4))$ and $E_o=2f_o+e_o\le E_0$. For a skew $a$, the antiunitary $W_a$ times conjugation translates the block characters by $s\mapsto\epsilon_s\chi_a(s)$ on $H_0$. Let $\mathcal C$ select those sending $Q$ to $Q'$. Their $E_a$ form a basis of the direct sum of $B_1\wedge B_2$ over unordered block pairs with that character difference. Indeed this is the joint eigenspace of the exterior-square actions by the eigenvalue formula in Section 2. It has $D/4$ pairs of dimension four, so $|\mathcal C|=D$.

On $\mathcal C$ the loss $1-P(a)$, and outside it $P(a)$, are bounded by $\tau=(\sqrt e+\sqrt f)^2\le3E_0/2<3/8$. This follows by projecting $W_a\bar x$ at its target and using $\|B-Q'\|_{\rm op}\le\sqrt e$ by principal angles. Put $\lambda=[1_{\mathcal C} (1-P)]=[1_{\mathcal C^c}P]$. Then $\kappa\ge2(1-\tau)\lambda\ge5\lambda/4$. By Parseval, $\lambda$ is the squared mass of the two edges outside the direct sum. This includes all terms across the cut at $D_4$, since the translation pairs the two internal blocks. For $x\wedge u_i$ the mixed terms across this cut add $2|\langle D_4 x,D_4 u_i\rangle|^2$ by orthogonality. Thus
$$
\lambda\ge(1-f_o)e_o+f_o(2-e_o)\ge E_o(1-E_o/4)\ge15E_o/16,\qquad
\kappa\ge75E_o/64.
$$
Moreover $[1_{\mathcal C} S_6]$ is the trace of $\Lambda^2 F_6$ on the direct sum. Each pair contributes
$$
\operatorname{tr}(B_1 F_6)\operatorname{tr}(B_2 F_6)-\|B_1 F_6 B_2\|_2^2
\le(\operatorname{tr}((B_1+B_2)F_6))^2/4.
$$
The pair traces lie in $[0,4]$ and sum to six. Concentration at four and two bounds the sum by five. Hence $[PS_6]\le5+3\lambda\le5+17\kappa$, justifying (D).

### Local particle bounds

Change by a Clifford to make $D_4$ a coordinate plane called block zero, and use its cosets as blocks. We show for any unit simple pair $\alpha$ with plane projector $P_\alpha$,
$$
\mathcal V(\alpha;Y)-2\le10E_1,\qquad E_1=\operatorname{tr}(P_\alpha(1-D_4)).
$$
Put $\beta_L=a_\alpha\omega_L$ with annihilation adjoint to left wedge by $\alpha$. On $j$-forms set $A_j(\alpha)=\sum_L c_{\beta_L}a_{\beta_L}$. Acting on the volume of $Y$ its expectation for $j=5$ equals $\mathcal V$ by expansion in the five basis vectors.

On an affine eight-point union of two blocks, restrict all four legs to it. Plane sums are exactly the internal ones, since a direction containing a plane there is internal. On the six modes orthogonal to the fixed legs,
$$
A_j(\alpha)\le\lfloor j/2\rfloor \quad(0\le j\le5).
$$
Indeed $A_2\le1$ by the common leg contraction, $A_3\le1$ by the bound for $C_2 C_2^*$ in Section 3. For each active $z$, $\sum_L\|a_z\beta_L\|^2=\|z\|^2$ by triple completion, so $\sum_L\|\beta_L\|^2=3$. In skew blocks the commutator of pair annihilation with creation is one minus the two occupations for each unit pair, and different blocks commute. Summing, the one-particle term is the particle number by the preceding density identity. Thus $\sum_L a_{\beta_L}c_{\beta_L}-A_j=(3-j)1$. The first sum vanishes at five and is the antiunitary Hodge conjugate of $A_2$ at four. This proves the bound. Fixed occupied legs reduce the active count.

If $\alpha$ lies in block zero, each $\beta_L$ is in a single block. A contributing direction projects to dimension at most one modulo the block directions, since a pair is internal. The other pair lies in the block specified by the projection. Hence the operators sum over blocks and preserve occupations. Each external block has four active modes, the same density identity and $A_2\le1$, giving $A_3=1$ and $A_4=2$ there by the commutator with constant two. Block zero has only two active modes. This proves the corresponding floor bound block by block.

### Charging all deficits

Take principal vectors relative to block zero and expand
$$
\alpha=c_0\alpha_0+\xi_1+\xi_2+\zeta,\qquad
\sum_i\|\xi_i\|^2\le E_1,\qquad \|\zeta\|\le E_1/2 .
$$
Here $\alpha_0$ is the internal unit pair, the $\xi_i$ keep one internal leg each, and $\zeta$ has both legs external. The summands are orthogonal and $E_1$ is the sum of squared sines. Let $\delta=\langle\alpha_0,L_Y\alpha_0\rangle\ge0$ by the block bounds with five particles.

Split $\xi_i=\sum_{b\ne0}\xi_{ib}$ by external leg. A cross term with $\alpha_0$ requires a direction projecting precisely to $\{0,b\}$. On the reference side the complementary pair has both legs in $b$, and on the other side one in zero and one in $b$. Three spectators are unchanged. Thus we may restrict to the union of zero and $b$, requiring $n_b\ge1$ and $j=n_0+n_b\ge2$ on both sides, where $n_i$ counts particles of the volume of $Y$ in block $i$. Decompose that projected volume by $j$ and an exterior basis of the other blocks into unnormalized components $\Omega_{jr}$. Define
$$
D_b(\gamma)=\sum_{j,r}\left(\lfloor j/2\rfloor\|\gamma\|^2\|\Omega_{jr}\|^2
-\langle\Omega_{jr},A_j^{0,b}(\gamma)\Omega_{jr}\rangle\right),
\qquad \delta_b=D_b(\alpha_0).
$$
Here $A_j^{0,b}$ uses the internal eight-point construction. Every combination of $\alpha_0,\xi_{ib}$ is simple since they share a leg. Thus $D_b$ is nonnegative on their span. Its mixed term agrees with the global one by locality and orthogonality. Since $D_b(\xi_{ib})\le2\|\xi_{ib}\|^2$, the absolute cross pairing is at most $\sqrt{2\delta_b}\|\xi_{ib}\|$.

We check $\sum_b\delta_b\le2\delta$. At the reference, diagonalize all block operators and occupations together. On a component with $k$ occupied external blocks let $z_i$ be the block eigenvalue, $d'_i=\lfloor n_i/2\rfloor-z_i$, $o_i=n_i\bmod 2$, $t=\sum_{i=0}^k o_i$. The global deficit is $(t-1)/2+\sum_i d'_i$. The summed local deficit is
$$
k d'_0+\sum_{b=1}^k d'_b+o_0(t-o_0).
$$
A term excluded because $n_0+n_b=1$ would contribute zero. The local eigenvalues are $z_0+z_b$ because these are exactly the contributing directions in that union. Since $t$ is odd, the last term costs at most $t-1$. If $k>2$ and $d'_0>0$ then at least two particles are in block zero, so the only possible occupations are $2,1,1,1$. Here $o_0=0$, $t=3$, $d'_0\le1$, again giving the comparison. This proves the sum bound without a dependence on the number of blocks.

Cauchy-Schwarz now gives $|\langle\alpha_0,L_Y(\xi_1+\xi_2)\rangle|\le\sqrt{8E_1\delta}$. Completing the square with $c_0^2\delta$ costs at most $8E_1$. The diagonal on the mixed part costs at most $E_1/2$. Centering at $3/4$ controls the cross term with $\zeta$ by $5E_1/4$, and its diagonal costs at most $E_1^2/8\le E_1/4$. These costs sum to $10E_1$. Apply this to edges $01,02$ with their respective five-spaces. The two leakages sum to $E_o$, giving
$$
\max(V,W)\le10E_o\le128\kappa/15 .
$$

## 10. Scalar closure with a retained defect

We strengthen the comparison slightly by reserving $1/24$ of $2J(C,C)$ in Section 5. Thus (D) holds with $J(C,C)/12$ added on the right and $R,g^2$ multiplied there by $\theta=23/24$. We prove
$$
\mathcal D-168E\ge J(C,C)/12 . \tag{F}
$$
If $d=0$ or $W=0$, (E) is nonpositive. Otherwise divide by $W(cd)^2$, equivalently scaling all shifted weights by $1/\sqrt{cd}$ before dividing by $W$. The probes stay fixed and the gap products scale quadratically. We now have $cd=1$, $a\ge b\ge c\ge1$, $w\le b^2-1$. In this paragraph $v=V/W\in[0,2]$, $m_v=\max(1,v)$, $Y_0=h+2k+3q$. Since $R\ge\Delta^2/5$ by Cauchy-Schwarz and the two probe estimates give $\kappa'/W\ge10v/21$, $\kappa/W\ge15m_v/128$, it suffices by (D),(E) to prove
$$
\begin{aligned}
0\le{}& A v\Delta^2+(15/128)m_v(\theta g^2+12s^2)-144v\Delta-168g+24s\\
&+168((v+2)b^2+bY_0),\qquad A=(12+\theta/5)10/21 .
\end{aligned}
$$
Here we weakened $d^2$ to one in the negative term and $a$ to $b$ in the positive term. The expression is affine on either side of one. Test $v=0,1,2$.

For $v=0,1$ use $Y_0\ge2\sqrt{\Delta+3g}$, since $Y_0^2-4\Delta-12g=(h-3q)^2+8kq$. For $v=2$ use twice the square root of the smaller of $\Delta+7g/2$ and $4\Delta/3+3g$. Indeed if that residual is less than $2g$, rescale to $q=1$. Then $8k<7-(h-4)^2$ and
$$
4k(h+k-5)\le(7/2)(h-4)_+\le3(h-3)^2.
$$
The second inequality follows by completing a square for $h\ge4$. Rearranging gives $(h-3)^2+8k\ge4\Delta/3$.

Write the chosen radicand as $\alpha\Delta+\beta g$. Put $Z=\alpha\Delta+\beta s$, $t=g-s\le17(b^2-1)$. Cauchy-Schwarz gives
$$
b\sqrt{Z+\beta t}\ge\sqrt Z+\sqrt{(b^2-1)\beta t}\ge\sqrt Z+t\sqrt{3/17}.
$$
Use $g^2\ge s^2+t^2$, $b^2\ge1+t/17$. The extra terms in $t$ are bounded below by
$$
(15\theta/128)m_v t^2+168t((v+2)/17+2\sqrt{3/17}-1).
$$
This is nonnegative for $v=1,2$. For $v=0$ the bracket exceeds $-1/20$ and $(168/20)^2/(4\cdot15\theta/128)<158$, covered by the constant $336$. Put $c_0=0$ and $c_v=2+v$ for positive $v$. It remains to show
$$
A v\Delta^2+B m_v s^2-144(v\Delta+s)+168(c_v+2\sqrt Z)\ge0,
\qquad B=15(12+\theta)/128.
$$
Use $2\sqrt Z=\inf_{\tau>0}(\tau+Z/\tau)$, valid also at zero. For each $\tau$ minimize the two quadratics independently on the nonnegative half-line. Set $z=6\tau/7$. Since $144^2/(672A)<16/3$ and $144^2/(672B)<61/3$, it suffices to prove
$$
c_v+7z/6\ge(16v/3)(1-\alpha/(vz))_+^2+(61/(3m_v))(1-\beta/z)_+^2 .
$$
Omit the first term for $v=0$, when $\sup (1-3/z)_+^2/z=4/81$ at nine by differentiation. For positive $v$ with $z\le\beta$ and first term active, dividing by $v$ shows that $v=2,\alpha=1$ is worst. For $z\ge\beta$ both terms are active. Multiply the difference by $z^2$, obtaining
$$
P(z)=(2+v)z^2+7z^3/6-(16v/3)(z-\alpha/v)^2-(61/(3v))(z-\beta)^2.
$$
Omit the last square in the first case. With $P=az^3+bz^2+cz+d$ put $\Gamma(r)=4a(c+br+ar^2)-(b+ar)^2$. Substitution gives the following rows in the order $(v,\alpha,\beta,r,P(r),\Gamma(r))$, with a dash denoting the omitted term.
$$
\begin{array}{cccccc}
2&1& - &1/3&31/162&65/108\\
1&1&3&9/4&3343/384&1345/192\\
2&1&7/2&7/2&145/48&1595/144\\
2&4/3&3&11/5&1333/6750&694/675
\end{array}
$$
In the first row $z\ge1/2$, and otherwise $z\ge\beta$, so $z\ge r$. Factor $P(z)-P(r)$ as $(z-r)(az^2+(b+ar)z+c+br+ar^2)$. The quadratic is positive by $\Gamma(r)>0$. This proves (F), and with Section 4 proves the theorem. In particular the original scalar test with $\theta=1$ follows as well.


## 11. Equality for all multiplicities

We now draw a consequence beyond the value statement. For Schmidt rank at most eight, every maximizer belongs to the local Clifford orbit of the sorted state, up to a global phase. This also covers repeated positive probabilities. A Clifford is a unitary normalizing the Pauli group.

### Both marginal matrices

Let $C_A,C_B$ be the two reduced densities. Combining (F) with the determinant estimate and the arithmetic mean of the two frame bounds gives
$$
F_{\rm CB}-F\ge(J(C_A,C_A)+J(C_B,C_B))/24.
$$
Tensoring with zero qubits leaves $J$ unchanged because the only new labels with nonzero expectation are strings of identities and $Z$ operators, with the normalization cancelling their multiplicity. Thus we can reason in the original registers. Each marginal of a maximizer has commuting nonzero Pauli coefficients in the sense that their labels commute pairwise. Extend the isotropic span and diagonalize by a Clifford as in Section 7. Each individual frame must attain the coordinate value, and its moment depends only on $N=\sqrt C$, including at degeneracies.

For a diagonal marginal the cube count in Section 1 applies to its actual coordinate locations. If the rank is at most seven, only lines and planes can contribute beyond single points. If it is eight, there is an additional $1344 M$ precisely for an affine three-space support. The plane sum alone is at most $L_*$ at every rank up to eight. Here are the details, including the equality information.

For each nonzero binary displacement $v$, order the entries on each pair $x,x+v$ with the larger at the smaller binary label. In the plane sum, planes containing direction $v$ are unchanged. Every other plane projects onto a plane in the quotient by $v$. Use the linear section with the leading bit of $v$ set to zero. Over each quotient plane the eight graph planes are the even choices of second endpoints. Their sum of products is half the sum of the product of the four pair sums and the product of the four signed differences. Sorting makes the latter product its absolute value. Repetition ends at the descending list because any inversion can be chosen and the label-weighted sum strictly decreases. This proves the plane bound. The same sequence sorts indicator functions of every strict upper level set, since thresholding commutes with sorting.

If the total is maximal, the plane sum is maximal and every sorting step preserves it. It also preserves the plane count of the support. Indeed a strictly improving quotient product for the support would require four nonzero differences of opposite product sign, hence would improve the weighted sum too. Thus the support has $0,0,0,1,1,3,7,14$ planes respectively at ranks one through eight. Its affine dimension is at most three. For five points use the plane plus one, and for six any two distinct planes in six points meet in a line, spanning a three-space. For seven, any chosen point lies on at least four planes because the other six carry at most three. Some pair shares two planes by counting the other three points on each. Their union has six points in a three-space. If the last point were outside it could not be in a plane with three of the six. For eight the nonzero cube term already forces the assertion. At four points use the one plane, and at smaller ranks the dimension claim is immediate.

Use an affine binary coordinate change to put this support in the first $2^k$ points with $k\le3$. Such changes are Clifford permutations, since they preserve translations and modulations up to signs. Sort within this flat. For a given displacement the swaps are a Boolean function on a quotient of dimension at most two. If the quotient has dimension two, the equality of the plane sum permits arranging an even number of swaps. With no ties this follows from the product sign, and with a tie a harmless extra swap adjusts parity. Every Boolean function with even truth-table weight on four binary points is affine in the sense of having degree at most one, as the quadratic coefficient is the parity of all four values. In dimensions zero and one all functions are affine. Thus each step is an affine shear, possibly with a translation, extending to the whole register. Both marginal matrices can be made exactly the same descending list by local Cliffords.

### The residual unitary on a tied eigenspace

Write the coefficient matrix on the common list of $r$ occupied labels as $RT$ with $R=\operatorname{diag}(\mu_i)>0$ and $T$ a unitary commuting with $R$. This follows from the two diagonal marginals. Let $K$ be the sum of fourth tensor powers of the compressed Hermitian Paulis divided by the ambient dimension, on the $r$-label space. It is identical on both registers since extra leading zero bits contribute cancelling multiplicities. Transposition leaves it fixed. In Section 1 the two normalized tensor sums are now $K_R=(R^{1/2})^{\otimes4}K(R^{1/2})^{\otimes4}$ and a conjugate by $T^{\otimes4}$ (or its inverse). Equality of the trace pairing with the common squared norm forces these matrices to agree. Invertibility and commutation remove the weights. Thus $T^{\otimes4}$ preserves $K$.

In particular $T$ sends each stabilizer vector supported in the list to another stabilizer vector. Indeed the expectation of $K$ on the fourth power of a unit vector is its one-register moment. The sum of squares of Pauli expectations equals the dimension, so moment one means all expectations are zero or of modulus one. There are then exactly $D$ saturated labels in dimension $D$. Their common eigenvector forces them to commute, giving precisely a stabilizer vector. Conversely a stabilizer vector attains one.

We record the elementary phase information for such a vector. The diagonal constraints of its maximal Pauli group impose an affine support. If the space of translations in the group has dimension $k$, the diagonal subgroup has dimension $n-k$, so the support is a single coset of that translation space. Translations force equal moduli there. Along any basis translation the amplitude ratio is a fixed fourth root of unity times a linear sign in the coordinates. Multiplying along a fixed ordered basis path from the origin of the flat shows that the phases, up to a common one, are
$$
i^{\sum_j a_j x_j}(-1)^{\sum_{j<l} b_{jl}x_j x_l},\qquad
a_j\in\mathbb Z/4,\quad b_{jl}\in\mathbb F_2 .
$$
Here the imaginary unit in this formula is denoted by $i$. Such phases are implemented by one-qubit phase gates and controlled signs, each Clifford by its action on generators. Uniform vectors on affine flats are stabilizer vectors by translations and modulations.

Postcompose $T$ by one Clifford sending $T e_0$ to $e_0$, fixing an overall phase. Every $(e_0+e_j)/\sqrt2$ is a stabilizer vector. Its image has overlap of modulus $1/\sqrt2$ with $e_0$, so by the support description it has exactly two coordinates. Thus the images of all $e_j$ are distinct coordinate vectors times fourth roots of unity. Every four-point plane in the list must go to a plane by applying the same argument to its uniform vector. Put $k=\lceil\log_2 r\rceil$ (zero at rank one). The prefix includes zero and the $k$ standard generators. Their images are independent relative to zero for $k\le3$. The only nontrivial possible dependence would make the three nonzero images sum to zero. When $k=3$, the label equal to the sum of the first two generators is also in the prefix and the plane through zero forces it to have that same image, contradicting distinctness. All other images are determined by planes, first for sums of two generators and then for the sum of three if present. The coordinate map therefore extends to a binary linear change. Undo it.

The phase parity on each plane sums to zero modulo two by the phase description. Remove one-qubit phase gates to fix the generator phases. Every remaining phase is a sign, by the same plane relations. Choose controlled signs to match the values on present sums of two generators. Only the sum of three might remain, and only at rank eight. The uniform eight-point vector also has stabilizer image, whose quadratic phase is already fixed by the values at weights zero, one and two. Hence the last sign agrees as well. This proves that $T$ extends on the occupied columns to a Clifford. For rectangular registers the argument uses a common ambient dimension $2^k$ for the occupied coordinates and extends gates by the identity on the additional qubits. Its transpose is also Clifford, so applying it on the second register realizes the coefficient matrix $RT$. This completes both directions of the orbit assertion.

## 12. A bound for the next rank

Suppose now $D\ge16$ and $U$ has nine columns. Order the nine products of eight amplitudes as $M_0\ge M_1\ge\cdots$, with $M_0$ omitting the smallest amplitude. Then
$$
Q\le L+14M_0+4M_1 .
$$
Indeed $S=N W_t N^\top$ still has even rank at most eight. For $T_t=U^*W_t\bar U$ let $p_j(t)$ denote the order-eight principal Pfaffians indexed in the same order as the products. The norm of the fourth divided wedge power is $\sqrt{\sum_j M_j^2|p_j(t)|^2}$ by expansion in the nine orthonormal wedges. It equals the product of the four paired singular values of $S$, counting zeros. Put $y=\|T_t\|_2^2/8$ and $x=\|(T_t)_{\widehat 0}\|_2^2/8$ with the latter restricted to the eight columns corresponding to $M_0$. The odd-dimensional contraction has a kernel, so $x\le y\le1$. The same exterior formula without weights and the arithmetic-geometric mean give
$$
\sqrt{\sum |p_j|^2}\le y^2,\qquad |p_0|\le x^2.
$$
Split the weighted vector into its first coordinate with coefficient $M_0-M_1$ and the remainder with coefficients at most $M_1$. Its norm is bounded by $(M_0-M_1)x^2+M_1 y^2$. Section 4 now applies with $[x]=7$ and $[y]=9$, by counting the 28 and 36 edges. This proves the claim, with the option to subtract $2(M_0-M_1)[x(1-x)]+2M_1[y(1-y)]$ from the bound. The seven-label comparison in Section 6 does not extend by this argument.


## 13. A full comparison in a rank-nine neighborhood

**Theorem.** In arbitrary registers take Schmidt amplitudes proportional to
$$
(\nu_0,\ldots,\nu_7,\tau),\qquad
\nu_0\ge\cdots\ge\nu_7>0,\qquad\sum_{i<8}\nu_i^2=1,\qquad
0<\tau\le10^{-7} M,\quad M=\prod_{i<8}\nu_i .
$$
Put $T=\sum_{i<8}\nu_i^4$. Then the maximum of the normalized moment is
$$
\frac{F_{\rm CB}(\nu)+14 T\tau^4+\tau^8}{(1+\tau^2)^4}.
$$
The sorted state attains it. No restriction is placed on the ambient dimension, on the frame, or on multiplicities among the first eight amplitudes. The smallness assumption is sufficient. The proof uses a quadratic loss for rotation away from a code and a separate loss for dispersion of the ninth direction among code translates.

### A support estimate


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

**Proof.** The overlap $x_t=\operatorname{tr}(P W_t\overline P W_t)/8$ lies in $[0,1]$. Its sum over all labels is $8D$ by Pauli averaging. The sum over skew labels is $7D/2$. Indeed $W_t/\sqrt D$ for these labels is an orthonormal basis of skew matrices. For every two different columns the squared matrix entries sum to $D/2$ because the skew part of their unit outer product with transpose has squared norm $1/2$. The eight diagonal entries vanish.

Assume $\delta<1/32768$, since the other case is automatic. Put $\alpha=64\delta<1/512$. Take $A$ to consist of the skew labels with $x_t\ge1-\alpha$. The omitted skew mass is at most $m/64$ by the definition of $\delta$, also at zero by direct inspection. Thus $|A|\ge(7/2-1/128)D$. Fix $a\in A$, put $B=A+a$ and let $K$ be its binary span.

Each antiunitary $W_t$ followed on its right by complex conjugation, for $t\in A$, moves $P$ by at most $4\sqrt\alpha$ in Frobenius distance, since the squared distance is $16(1-x_t)$. A word of length $j$ costs at most $4j\sqrt\alpha$ by isometry. Up to phase its label is the sum, with conjugation remaining precisely at odd length. Every element of the sevenfold sum of $B$ uses at most eight labels of $A$ in an even word. Thus its ordinary overlap $\operatorname{tr}(P W_t P W_t)/8$ is at least $1-64\alpha$. These ordinary overlaps also sum to $8D$. The sevenfold sum therefore has size at most $64D/7$.

Every element of $K$ is a sum of at most five elements of $B$. Otherwise a shortest path with steps in $B$ and length at least six has vertices at steps zero, three and six whose translates of $B$ are disjoint. An intersection would join two vertices in at most two steps. All three translates lie in the sevenfold sum since $0\in B$, contradicting $3|B|>64D/7$. Consequently $|K|$ is either $4D$ or $8D$.

If $|K|=4D$, more than three quarters of $a+K$ are skew. A binary quadratic sign on an affine space is either constant or has mean of modulus at most $1/2$. Indeed for nonzero polar form choose two directions with pairing one. On every parallel four-point square the product of the signs is negative, giving the bound. For zero polar form a nonconstant affine character is balanced. Hence all of $a+K$ would be skew. Each of its labels is represented by an odd word of length at most seven. This gives skew mass at least $4D(1-49\alpha)>7D/2$, impossible.

Now $|K|=8D$. Every label in $K$ has an even word of length at most six. Write $L=K^\perp$ for the symplectic orthogonal, of size $D/8$. Averaging the ordinary overlaps over $K$ cancels all Pauli coefficients outside $L$. Consequently
$$
\frac1{|L|}\sum_{t\in L}\left(\frac{\operatorname{tr}(PW_t)}8\right)^2\ge1-36\alpha .
$$
The labels with squared expectation above one half in the state $P/8$ commute, since a real linear combination of two anticommuting Paulis squares to the sum of the squares of its coefficients times the identity. These labels occupy more than half of $L$ by the last inequality. They span it, so $L$ is isotropic. Choose signs on independent generators and multiply to make a commuting group. Its joint spectral projections $Q_i$ have rank eight, by expanding each projection and taking the trace. Character orthogonality identifies the last average with $\sum_i(\operatorname{tr}(PQ_i)/8)^2$. The probabilities sum to one, so their maximum is at least this large. This proves the bound since $36\alpha=2304\delta$.


Here $\delta=[z(1-z)]$ of Section 4. In particular with $P$ the leading eight-dimensional support of a single frame and $Q$ a nearest code,
$$
F_{\rm CB}(\nu)-G(\nu)\ge192M\delta\ge(192/32768)M\ell(P).
$$
This uses (F), not a comparison of the plane sums by themselves.

### Coordinates and the polynomial

Work with one frame by Section 1. A Clifford and its conjugate make $Q$ the subspace with high register label zero and low dimension eight. There is an anti-Hermitian $K$, off diagonal between $Q$ and its complement, with $\exp K$ sending $Q$ onto $P$. Take the principal plane rotations, including right angles. With $h=\|K\|_{\rm op}$,
$$
h\le(\pi/2)\sqrt{8\ell(P)}\le5\sqrt{\ell(P)}.
$$
In the pulled-back coordinates let $\phi$ be the paired state for $\nu$ in the code, and $y$ the unit ninth vector orthogonal to the code. Set $\psi=y\otimes\bar y$. The high label consists of the two local high labels together. Thus $\phi$ is supported at $(0,0)$ and $\psi$ only at $(a,b)$ with $a,b\ne0$. For $0\le s\le1$ rotate by $U_s=\exp(sK)\otimes\overline{\exp(sK)}$. Use unnormalized moments, homogeneous of degree eight, writing
$$
F(U_s(\phi+\tau\psi))=\sum_{j=0}^8 A_j(s)\tau^j .
$$
By the support estimate,
$$
A_0(1)\le F_{\rm CB}(\nu)-Mh^2/5000,\qquad A_8(1)\le1 .
$$
Expand $y=\sum_{a\ne0}\sqrt{w_a}|a\rangle v_a$ with unit low vectors on occupied labels and $\sum w_a=1$. Write $L=1-(\sum w_a^2)^2$ locally, so the letter now measures dispersion among high labels. Below, brackets denoting an average over Paulis in a space of dimension $d$ use the factor $1/d$, not $1/d^2$.

### The first surviving coefficient

For a joint Pauli at $s=0$ let its expectation on the sum be $\alpha+\tau\gamma+\tau^2\beta$, with $\gamma$ twice the real part of the cross matrix element. The coefficient $\alpha$ lives on zero high translation and is independent of high modulation, while $\gamma$ lives only on nonzero translations. On zero translation the modulation average of $\beta$ vanishes. Thus $A_1(0)=A_2(0)=A_3(0)=0$. We claim
$$
A_4(0)\le14T(1-L).
$$
The low coefficient matrix of $\phi$ is a positive $8$ by $8$ matrix $N$ of eigenvalues $\nu_i$. Write $C=N^2$ and use $i,j$ for low Pauli labels. On zero translation let $\alpha_{ij}=\operatorname{tr}(N W_i N W_j^\top)$. The sum of its squares in each row divided by eight is $\operatorname{tr}(C W_i C W_i)\le T$ by Parseval and Cauchy-Schwarz, and likewise in each column. On averaging $\beta^2$ in the high modulations at this translation we get a sum over $a,b$ of $w_a^2w_b^2 r_i^2 t_j^2$, with $r_i,t_j$ the low expectations for $v_a,\bar v_b$. For each pair,
$$
64^{-1}\sum_{i,j}\alpha_{ij}^2 r_i^2 t_j^2
\le64^{-1}\sum_{i,j}\alpha_{ij}^2(r_i^4+t_j^4)/2\le T,
$$
since each expectation list has fourth sum at most eight. This bounds the $6\alpha^2\beta^2$ contribution.

At nonzero high translation $(a,b)$ the cross term involves exactly the component at that label. Half the high modulations put the matrix element on each of the real and imaginary axes, up to signs, in the sense that the real parts are those of $z$ and $iz$ up to sign for a fixed $z$. Thus the modulation average of $\gamma^4$ is at most
$$
8w_a^2 w_b^2|\langle W_i v_a,N\overline{W_j}\,v_b\rangle|^4.
$$
Here one may replace $\overline{W_j}$ by $W_j$ inside the absolute value since they differ only by a sign. For fixed $i$, summing the fourth powers over $j$ and dividing by eight gives at most $\|N W_i v_a\|^4$ by the second-moment identity and the maximum term bound. Finally
$$
8^{-1}\sum_i\langle v_a,W_i C W_i v_a\rangle^2
=8^{-1}\sum_i (\operatorname{tr} C W_i)^2 r_i^2\le T
$$
by character orthogonality. This proves the claim, since modulation averaging has already supplied the entire normalization on the high labels.

### Terms with moving support

We give the derivative bounds to make the size and uniformity of the neighborhood explicit. In joint dimension $d$ the multilinear expression for the moment is
$$
d^{-1}\sum_W\prod_{i=1}^4\langle a_i,W b_i\rangle .
$$
Its absolute value is bounded by the product of the eight norms. Apply Cauchy-Schwarz and Pauli Parseval on two factors and the pointwise bound on the other two. There are $\binom8j$ terms in $A_j$. A differentiated slot costs at most $2h$ and two derivatives on a slot at most $4h^2$ by the generator of $U_s$. Hence
$$
|A_j(1)-A_j(0)-A_j'(0)|\le128\binom8j h^2 .
$$

For every $y$ here, $A_1'(0)=A_2'(0)=0$. For the first derivative of the term $4\alpha^3\gamma$, only the derivative of $\gamma$ at zero high translation could contribute. A single infinitesimal rotation can change the high label on one side only, so it cannot connect the two supports there. For $6\alpha^2\gamma^2$ both possible derivatives vanish by disjoint translations. For $4\alpha^3\beta$ the derivative of $\alpha$ vanishes on zero translation by the off-diagonal generator. The modulation average of the derivative of $\beta$ is zero there since this average uses only the projected component at $(0,0)$ and this component starts at zero.

Take a label $a$ of largest weight and $y_0=|a\rangle v_a$. At this single label all derivatives $A_j'(0)$ vanish. Indeed the two occupied joint high labels are $0$ and $(a,a)$. The Pauli signs trivial on these labels fix the vector, and averaging the signs kills every direction outside their binary span. The moment is invariant under each such sign. Every infinitesimal off-diagonal rotation points outside that span, as it changes just one of the two equal labels. This proves vanishing for every $\tau$ and hence coefficientwise. At $s=0$ the coefficients of orders five through seven also vanish for $y_0$. On zero translation the mixed sixth-order term contains an odd power of the nontrivial modulation character. On the other translations only the cross term can be nonzero.

Since $1-w_a\le L$, $\|\psi-y_0\otimes\bar y_0\|\le 2\sqrt{2L}$. Telescope the at most eight tail slots in the differentiated multilinear sum, using the same derivative bounds on differences. This gives
$$
|A_j'(0)|\le384\binom8j h\sqrt L\qquad(3\le j\le7).
$$
To bound $A_j(0)$ for $5\le j\le7$, rotate $y_0$ to $y$ along the unit great circle of angle at most $(\pi/2)\sqrt L$. The orthogonal direction has no high component at zero or $a$. Its first variation in the paired tensor is again outside the binary span of $0,(a,a)$, so the first derivative vanishes by the same signs. The second derivative estimate applies with the angle in place of $h$ because only the tail slots move. Thus
$$
\sum_{j=5}^7 |A_j(0)|\tau^j\le 10^5 L\tau^5 .
$$
These estimates include $L=0$ by direct evaluation.

### Absorption

Relative to $F_{\rm CB}(\nu)+14T\tau^4+\tau^8$ the excess is at most
$$
\begin{aligned}
&-Mh^2/5000-14T L\tau^4+10^5 L\tau^5\\
&\qquad +10^5 h\sqrt L\,\tau^3+(1024\tau+32768\tau^2)h^2 .
\end{aligned}
$$
For the linear derivative term use $384\sum_{j=3}^7\binom8j<10^5$. The last two coefficients come from the second derivative remainders, separating $j=1$. The mixed term costs at most $L\tau^4/2+5\cdot10^9 h^2\tau^2$. As $M\le1$, $\tau\le10^{-7}M$ and $T\ge1/8$,
$$
1024\tau+(32768+5\cdot10^9)\tau^2<M/5000,\qquad
1/2+10^5\tau<14T .
$$
This proves the bound. The coordinate state has no new plane through the ninth point, so only the singleton and line terms change. Normalization gives the formula in the theorem. At equality the first eight directions fill a stabilizer code and the ninth belongs to one other character block of that code.

## 14. The maximizing orbit in the same neighborhood

For equality in one frame we have $h=L=0$. The eighth coefficient must equal one, hence the ninth vector is a stabilizer vector by multiplicativity and Section 11. Its low part $v$ in its unique block is also a stabilizer vector. Equality in the estimate of $6\alpha^2\beta^2$ forces $\operatorname{tr}(C W_i C W_i)=T$ for every low label with $|\langle v,W_i v\rangle|=1$. Indeed these are exactly the labels contributing to the row fourth powers and the discarded deficits were all nonnegative. Thus $C$ commutes with the stabilizer of $v$, by the squared norm of $C-W_i C W_i$. The low part of the leading density and $v$ are diagonal in the same Clifford basis.

By equality of the leading moment we can sort the eight leading entries using the affine operations of Section 11. An invertible linear change of the high bits sends the occupied external label to the first nonzero high label. A translation of low bits controlled by that high bit fixes block zero and puts the ninth point at label eight. Thus both marginals can again be put on the sorted list. Section 1 forces equality separately on each side, with no need to increase either register for this argument. When registers differ, the individual frame moment is unchanged by extra zero qubits, so the single-frame reasoning applies to each original dimension.

Finally the residual $T$ of Section 11 acts separately on the first eight labels and on the ninth, since the smallest amplitude is strictly separated. Preservation of the fourth tensor sum on the nine labels restricts to preservation of the corresponding compressed sum on the first eight. The construction in Section 11 extends its first block by a low Clifford. To see that the phase on the ninth column can be realized consistently, use the coordinate argument of that section directly on the nine columns. Send the image of zero to zero, then every image is a coordinate up to a fourth root. The first eight images fill a three-space by the plane relations, so the ninth is independent of it. Extend the binary map by this fourth generator. A phase gate on that generator matches its phase while fixing the first eight points. This proves that the maximizing states throughout the indicated rank-nine neighborhood also form one local Clifford orbit.

## 15. A spectral gap at rank nine

In this section the gap is relative. It involves only the two smallest amplitudes. There are no conditions on the ratios among the first eight. Order the amplitudes as
$$
\nu_0\ge\cdots\ge\nu_7\ge t>0,\qquad
M=\prod_{i<8}\nu_i,\quad T=\sum_{i<8}\nu_i^4,\quad
\ell=\nu_7^2,\quad \tau=t^2/\ell .
$$
In Sections 15 to 19 the amplitudes may be left unnormalized, with the moment divided at the end by the fourth power of the sum of their squares.

**Theorem.** For arbitrary qubit registers the ordered value is the exact maximum if $3t^2\le\nu_7^2$. In this range the only maximizing states form the local Clifford orbit of the ordered coordinate state, up to phase. If both Schmidt spaces lie in sixteen-dimensional stabilizer codes it suffices that $2t^2\le\nu_7^2$.

The value in homogeneous units is $F_{\rm CB}(\nu)+14Tt^4+t^8$, where the first summand uses just the leading eight. A plane or three-space cannot have exactly one point outside the leading coordinate three-space. The new range includes the one in Section 13, since $M\le\nu_7$ when the first eight have unit Euclidean norm. The proof below does not need the small-rotation estimate. Section 18 proves the version for codes. In every support test below one applies the single-frame bound on each side, allowing different tests on the two frames.

### Weighted four-set masses

Fix a frame, take $p_i=\nu_i^2$ for $i<8$ and $p_8=t^2$. Give a four-set $J$ weight $w_J=1$ if it avoids label eight and $w_J=\tau$ otherwise. Write
$$
X_A=\sum_{J\supset A}w_J x_J,\qquad
X=X_\varnothing,\quad W_i=X_{\{i\}},\quad V_{ij}=X_{\{i,j\}} .
$$
Only $A$ in the first seven labels will be needed. For $k=|A|\le3$ let $B_A$ count the internal mass completing $A$ on the first eight, and $C_A$ the additional mass using label eight, both unweighted. Then
$$
(4-k)B_A+C_A\le\binom{8-k}{3-k}.
$$
Indeed count all triples containing $A$ in the leading eight and apply triple completion. The ordered reference through $A$ attains the bound for $B_A$ with $C_A=0$. In particular
$$
\begin{array}{ll}
W_i\le7&(\tau\le1/3),\\
V_{ij}\le3&(\tau\le1/2),\\
X_A\le1&(|A|=3,\ \tau\le1).
\end{array}
$$
For the total this method would require $\tau\le1/4$. We prove the stronger bound
$$
X\le14\qquad(\tau\le1/2). \tag{G}
$$

### A pointwise estimate for the skew compression

At one skew Pauli label write the nine-column compression as
$$
\begin{pmatrix} Z&v\\-v^\top&0\end{pmatrix}.
$$
By unitary congruence on the first eight put $Z$ in four two-by-two skew blocks with paired singular values $\sqrt{u_j}$, $1\le j\le4$. Write $v_j$ for the corresponding two-component parts of $v$. Since the matrix is contractive,
$$
vv^*\le I-ZZ^*,\qquad
\sum_{u_j<1}\frac{\|v_j\|^2}{1-u_j}\le1 ,
$$
and $v_j=0$ at $u_j=1$. These follow by compressing the product with the adjoint and dividing on the range of the positive diagonal difference.

Scale the last column and row by $\sqrt\tau$. The squared norm $D_2$ of the second divided wedge power of the resulting two-form is
$$
D_2=\sum_{j<k}u_j u_k+\tau\sum_j\|v_j\|^2\sum_{k\ne j}u_k .
$$
Indeed the terms with the last basis vector use one block of $Z$ and a component of $v$ from another block. For an upper bound concentrate all the available mass $\|v_j\|^2/(1-u_j)$ on a single block. Equivalently maximize over the simplex also allowing the zero vector. Choose that block with value $h$, and let $s$ be the mean of the other three values. The zero option is bounded by any of these estimates. With $x=(h+3s)/4$ one gets
$$
D_2\le 3s^2+3s(h+\tau(1-h))\le6x .
$$
At $\tau=1/2$ the last difference, right minus left, is $3(1-s)(2s+h)/2$. Thus (G) follows by taking brackets, since $[D_2]=3X$ by Section 2 and $[x]=7$ by the leading edge count.

### The Pfaffian term for all amplitude ratios

In fact at every $\tau\le1$ one has
$$
Q-L\le M X . \tag{H}
$$
To see this, consider the nine maximal Pfaffians of the unweighted compression in the original ordered frame. Weighting by the amplitudes multiplies the coordinate omitting label eight by $M$, and the coordinate omitting $i<8$ by $Mt/\nu_i\le M\sqrt{\tau}$. Their resulting Euclidean norm is therefore at most $M$ times the corresponding norm for the compression scaled only at the last index as above. This comparison is made before the change of basis on the first eight. The norm for the scaled compression is invariant under that change of basis.

If the latter compression has four paired singular values $\sigma_j$, allowing zeros, the norm is $\prod_j\sigma_j$. The six numbers $\sigma_j^2\sigma_k^2$ with $j<k$ have geometric mean $\prod_j\sigma_j$ and sum $D_2$. Hence the norm is at most $D_2/6$. Apply the opposite-edge inequality of Section 4 to the fully weighted skew matrix, whose even rank is at most eight. The factor six there and the frame factor $1/3$ give $Q-L\le 2M[D_2/6]=MX$. In particular (G) handles the entire correction at $\tau\le1/2$.

## 16. The signed argument with a weighted last point

Put $d_i=p_i-\ell$ on the first seven labels and set $\lambda_{01}=s+\Delta,\lambda_{02}=s$, with the coefficients of Section 5 and every other $\lambda_{ij}=0$. In this section $s$ is again the probe multiplier. Put $L_*$ equal to the ordered plane sum on the first eight. Define
$$
\begin{aligned}
Z_*={}&7\ell^4(X-14)+7\ell^3\sum_{i<7}d_i(W_i-7)\\
&+\ell^2\sum_{i<j<7}(7d_i d_j-\lambda_{ij})(V_{ij}-3).
\end{aligned}
$$
The following sufficient condition works at any ratio:
$$
M(X-14)+ Z_*/4\le0 . \tag{K}
$$
In particular (K) holds when $X\le14$ and the indicated vertex and pair bounds hold on active vertices and pairs. A vertex is active if $d_i>0$, and a pair if both vertices are active. The pair coefficients are nonnegative since $s\le d_0d_2$ and $\Delta\le d_0d_1\le d_0^2$, with $d_1\ge d_2$. In particular both coefficients are zero when the corresponding product vanishes. Sections 15 and 16 thus give the arbitrary-register theorem.

**Proof of the criterion.** Keep the gaps, both probes and $s,\Delta,w$ of Section 5 for the first eight entries. In the prefix calculation take $p_8=t^2$, $p_9=0$. The odd ninth prefix has internal edge mass at most four. Adjacent pairing still attains all prefix maxima and leaves the last point unmatched. Thus $m_0$ and all the losses used at the specified smaller prefixes are unchanged. The proof of (C) uses only the first three drops. All omitted contributions are nonnegative. Polarization in (D) now uses $U_1,U$ on all nine labels, with the same reference values since no reference plane contains label eight. The estimate involving $S_6$ is unchanged.

In $7(L-L_*)-sU-\Delta U_1$, divide each term containing label eight by $\tau$ and give that set the compensating weight $\tau$. This is exact because $p_8=\ell\tau$ occurs to power one and neither probe includes eight. Expand all other probabilities as $\ell+d_i$, with $d_7=0$. In degrees zero through two the sum is exactly $Z_*$. The cubic contribution is nonpositive by the triple bound and nonnegativity of the coefficients in Section 6. The quartic terms are precisely the seven-label terms estimated there. Consequently (E) holds with $Z_*$ added to its right side. Sections 7 through 10 apply to the same leading labels, with the same commutation reserve. Multiplication by 24 in (D) yields
$$
\mathcal D\ge168(L-L_*)-24 Z_*+J(C,C)/12 .
$$
The homogeneous single-frame excess over the ordered value, divided by 96, is therefore at most
$$
M(X-14)+Z_*/4-J(C,C)/1152
$$
by Section 2 and (H). This proves the criterion and the reserve.

### Equality whenever the commutation reserve is retained

In any comparison here retaining a strictly positive multiple of $J(C,C)$, equality makes each marginal Clifford diagonal by Section 11. The plane sum of any coordinate arrangement is at most the ordered sum by the displacement argument there. Among nine distinct labels there is at most one affine three-space since two different ones intersect in at most four points. Its product of amplitudes is at most $M$. The coordinate cube count therefore requires such a space at equality, with a smallest amplitude left out. In particular this step works also for a tied smallest value. No plane has just one label outside that space. Inside the eight points the parity argument of Section 11 sorts the amplitudes by an affine map. Use a linear extension in the quotient and a controlled translation to send the remaining label to eight.

The residual unitary preserves the compressed fourth tensor as before. After a Clifford sends the image of the origin to the origin, the two-point superpositions force every column to be a coordinate vector up to a fourth root of unity. The images of the first eight labels form a three-space by preservation of planes. The ninth image is independent of it. The first three binary generators and their quadratic phase data are handled exactly as in Section 11. Extend the binary map by the fourth generator, and put the required fourth root on it by a phase gate. These arguments also apply if the residual unitary initially mixes the ninth label with other labels of the same weight. This proves the orbit assertion for the relative-gap theorem and for the remaining tests below.

## 17. A test for all amplitudes on a given support

### An intrinsic condition on the nine-dimensional space

Let $V$ be the Schmidt space on one side. Suppose there is a unit vector $z\in V$ such that
$$
F^*(z\wedge\theta)=0\qquad\text{for every }\theta\in\Lambda^3 V . \tag{L}
$$
Here $F$ is the plane-column map of Section 2. There is no requirement that $z$ be an eigenvector. Then the separate incidence bounds of Section 16 hold for every orthonormal basis of $V$.

It suffices to treat the unweighted masses at $\tau=1$, since reducing $\tau$ can only decrease them. Denote the unweighted total by $T_9$. To see this put $R=V\cap z^\perp$. Computing the full trace in a basis adapted to $z$ gives $T_9\le14$ by triple completion on the eight remaining vectors. For a specified unit vector $u$ the score through $u$ is the sum of $\|F^*(u\wedge e_J)\|^2$ over a complete orthonormal triple basis in $V$. This sum is independent of the chosen triple basis. By (L) we can restrict the triples to $R$ and replace $u$ by its projection into $R$. Normalizing that projection, when nonzero, gives the bound seven by counting the pairs among the other seven vectors, each counted three times after completion. For a prescribed orthonormal pair the same reasoning uses the projected two-form. Its norm is at most one and, unless zero, its normalization is simple. In $R$ the remaining six labels give pair score at most three by double counting. This proves the assertion.

For example, take any stabilizer group with a decomposition into simultaneous character spaces. Let $R$ have dimension eight inside a single character space and let $z$ be any unit vector orthogonal to that whole character space. The sum of the four character labels of three vectors in $R$ and one component of $z$ is nonzero. Thus their exterior product is killed by the invariant projection in Section 2. This proves (L), including arbitrary superpositions of the other character spaces. In particular **every** nine-dimensional support containing an eight-dimensional stabilizer code qualifies, with arbitrary Schmidt bases and arbitrary positive amplitudes. This is a statement about the support. A generic nine-dimensional support is not assumed to contain a code.

## 18. Four logical qubits

Let the nine-dimensional space on each side be contained in a sixteen-dimensional stabilizer code, possibly with different codes. The ordered comparison holds for $\tau\le1/2$ by the argument below. There is also a conclusion without any gap restriction.
$$
\nu_0\ge \nu_1=\cdots=\nu_7\ge t>0
\quad\Longrightarrow\quad
\text{the ordered value is maximal.}
$$
The same holds for a general ordered spectrum if, in some Schmidt frame on each side, all but at most one of the vectors with $\nu_i>\nu_7$ are stabilizer vectors. Equality has the orbit description in Section 16.

For the incidence estimates we may use $\tau=1$ to upper-bound the total and each vertex mass. Here $T_9$ is the unweighted total and $W_i$ denotes the unweighted vertex mass. After a Clifford change and removal of fixed bits the ambient dimension is sixteen. This reduction preserves the moment by multiplicativity. In a complete orthonormal basis the total four-set mass, the mass through one label, the mass through two and through three are $140,35,7,1$ respectively by exact triple completion. Write $Y$ for the seven-dimensional orthogonal complement of the support and $T(Y)$ for its internal mass. Inclusion and exclusion give
$$
T_9=140-7\cdot35+21\cdot7-35+T(Y)=7+T(Y)\le14 .
$$
The last step is the seven-label estimate of Section 6. For a fixed support vector complete it to a basis containing a basis of $Y$. The same calculation gives
$$
W_i=35-7\cdot7+21-\sum_{J\subset Y,\, |J|=3}x_{J\cup\{i\}}\le7
$$
with the sum over the chosen basis labels. Thus for $\tau\le1/2$ only the pair condition remains, and this follows directly from Section 15. For the unrestricted ratio and a pair including a stabilizer vector, the fixed-leg argument in Section 7 with seven other vectors applies. In detail the relevant score is the difference of expected counts of zero-sum triples in coordinate samples of sizes eight and seven. Adding a point to seven points creates at most three triples. As in that argument the projection onto samples having at least $k+3$ triples after creation annihilates all samples having fewer than $k$ before creation. The wedge creation has norm one, so summing the tail inequalities gives the bound three. This covers every active pair in the second assertion. In the first there is no active pair. Condition (K) proves both statements.

In general four-qubit dimension the remaining pair term has a particularly short description. The completion graph for two selected vectors has degree one at every remaining vertex. For unweighted masses the two parts of size seven on the support side and the complement side therefore have equal internal mass, by subtracting their cut contributions. The estimate by degrees alone is $7/2$, which does not imply the needed bound three. Neither (K) nor (L) is asserted for all nine-frames.

### A stabilizer at an active vertex

Even in larger registers, if a vertex itself is a stabilizer vector then its unweighted mass among nine labels is at most seven. Reduce it to coordinate zero. As in Section 7 its mass is the expectation of the number of zero-sum triples in a coordinate sample of eight nonzero labels. Each vertex of such a sample lies in at most three triples, by pairing the other seven points. If eight triples occurred, every vertex would have degree three. For a vertex $a$ the six paired neighbors would then sum to $a$, and the sum of all eight labels would equal the unique unpaired neighbor. That neighbor cannot be the same for every vertex, since it must differ from the vertex itself. This contradiction gives the claimed bound. Thus in arbitrary registers the $1/2$ bound on $\tau$ also suffices if on both sides every active vector is a stabilizer vector, including the case of no active vectors.

The general problem at rank nine still requires control beyond these tests. The criterion (K) allows a surplus in one incidence to be paid for by another. Violating it would only invalidate this particular sufficient comparison.

## 19. A uniform improvement using the top amplitude

**Theorem.** For completely unrestricted frames the conclusion of Section 15, including the equality orbit, holds up to
$$
5t\le3\nu_7 .
$$
The argument pays for a possible excess at a single heavy vertex out of the commutation reserve. In particular it is not necessary to assume that (K) holds for every frame.

### A quadratic bound for one vertex

Use the notation of Sections 15 and 16. It suffices to take $1/3<\tau\le9/25$. Write $\gamma=\tau-1/3\le2/75$. Fix the eight other columns and vary the column at a given leading vertex over the ambient Hilbert space. Let $B(a)$ count the four-set mass through that column $a$ and label eight. Write $W_\tau(a)$ for the weighted vertex mass. Both are positive Hermitian forms, defined by the sums of squared wedge contractions without requiring $a$ to be normalized. Put
$$
A(a)=7\|a\|^2-W_{1/3}(a).
$$
On the whole space $0\le A\le7I$ and $0\le B\le(7/2)I$. Here one needs bounds even when $a$ is not orthogonal to the fixed columns. By homogeneity take $\|a\|=1$. Let $H_k$ be the sum through $a$ over triples from the first $k$ fixed columns, with label eight placed last. Then $W_{1/3}=(2H_7+H_8)/3$. Project the fixed columns into $a^\perp$, which does not change a wedge with $a$. Choose nested spaces of dimensions seven and eight in $a^\perp$ containing the respective projected lists. This is possible by extending the first span to dimension seven and adjoining the last projection, extending again if necessary. For each $k$ the projected column map into the chosen space is a contraction. Its third exterior power is a contraction as well. Composing the map $\theta\mapsto F^*(a\wedge\theta)$ on the right with it can only decrease the squared Hilbert-Schmidt norm. Thus a single orthonormal basis adapted to these nested spaces gives simultaneous upper bounds for $H_7,H_8$. Section 15 in this basis gives $W_{1/3}\le7$.

For $B$ keep the pair consisting of $a$ and the last column. Their wedge is zero or a multiple of an orthonormal pair wedge, with multiplier of modulus at most one. In the latter case project the remaining seven columns off the pair. Use the same contraction argument on the second exterior power, enlarging the projected span to dimension seven. Each of the seven possible third labels gives mass at most one by triple completion and each set is counted twice. This gives the stated bound for $B$.

For every scalar multiple $v$ of a stabilizer vector one has
$$
(2/3) B(v)\le A(v) .
$$
For a unit stabilizer vector orthogonal to the eight columns this is the final vertex estimate of Section 18. Otherwise project the eight columns onto its orthogonal complement. Their third exterior map is a contraction into the third exterior power of some eight-space there. Composing with that contraction cannot increase the squared Hilbert-Schmidt norm of the map sending a triple to its contracted wedge with $v$. This proves the same bound for the unweighted total through $v$ and hence the displayed inequality.

Let $a$ now be the given unit column, $P=aa^*$ and $j=J(P,P)$. There is a multiple $v$ as above with $\|a-v\|^2\le4j$. Indeed for $c_s=\operatorname{tr}(P W_s)$,
$$
2j=D^{-1}\sum_s c_s^2(1-c_s^2).
$$
This follows from the commutator formula of Section 5. Labels with $c_s^2>1/2$ commute since an anticommuting pair has squared expectations summing to at most one, by squaring a real linear combination. Extend them to a maximal commuting label space. The normalized mass $D^{-1}\sum c_s^2$ outside that space is at most $4j$. Inside, orthogonality in the corresponding stabilizer basis identifies this mass with the sum of squares of the coordinate probabilities of $a$. Their largest is therefore at least $1-4j$. Take $v$ to be the orthogonal projection onto a largest coordinate line.

By the triangle inequalities for the two seminorms,
$$
\sqrt{2/3}\sqrt{B(a)}
\le\sqrt{A(a)}+(\sqrt7+\sqrt{7/3})\|a-v\|.
$$
Writing $c=\sqrt7+\sqrt{7/3}$, completing a square in $\sqrt{A(a)}$ gives
$$
\begin{aligned}
W_\tau(a)-7&=\gamma B(a)-A(a)\\
&\le \frac{\gamma c^2}{2/3-\gamma}\|a-v\|^2
\le 3j .
\end{aligned}
$$
Here $c^2<18$ and $\gamma/(2/3-\gamma)\le1/24$. The separate elementary upper bound $\gamma B(a)$ also remains available.

### Balancing the two estimates

Set $R=p_0/\ell$, $S=p_1/\ell$, $r_i=p_i/\ell$ and let $b$ be the unweighted mass of the four-sets using label eight. For $B_i$ the part through vertex $i$, every such four-set contains three leading points. Hence
$$
\sum_{i<7}(r_i-1)B_i\le(R+2S-3)b,\qquad
\sum_{1\le i<7}(r_i-1)B_i\le3(S-1)b .
$$
By (G) at one half, $14-X\ge(1/2-\tau)b$. Every pair term in $Z_*$ is nonpositive. Divide the single-frame upper bound at the end of Section 16 by $7\ell^4/4$. Its result is bounded above by
$$
\begin{aligned}
&-(1/2-\tau)\left(1+\frac{4M}{7\ell^4}\right)b\\
&\quad+\sum_{i<7}(r_i-1)(W_i-7)
-\frac{J(C,C)}{2016\ell^4} .
\end{aligned}\tag{M}
$$
In particular, at any $1/3\le\tau\le1/2$ a further sufficient spectral test is
$$
(\tau-1/3)(r_0+r_1+r_2-3)
\le(1/2-\tau)\left(1+\frac{4M}{7\ell^4}\right).
$$
Indeed the elementary bound and the three largest increments suffice. This criterion retains the entire last term of (M).

Return to $\tau\le9/25$. Then $\gamma\le2/75$ and $1/2-\tau\ge7/50$. We give all details of the scalar division into cases. It is enough for the spectral test above to show
$$
R+S+r_2-3\le21/4+3\sqrt{RSr_2}. \tag{N}
$$
Indeed $M/\ell^4\ge\sqrt{RSr_2}$ and $(7/50)/(2/75)=21/4$.

If $1\le R/S\le4$, use $R+2S\le3\sqrt{RS}$, which follows by factoring $(\sqrt{R/S}-1)(\sqrt{R/S}-2)\le0$.

If $4S<R\le2S+52/3$, consider the convex function
$$
v\longmapsto R+S+v-3-3\sqrt{RSv},\qquad 1\le v\le S .
$$
Its derivative is negative throughout this interval since $R>4S\ge4$. Thus it suffices to take $v=1$. At fixed $S$, $R+S-2-3\sqrt{RS}$ increases with $R$ above $4S$. At $R=2S+52/3$ this expression decreases with $S$, since the derivative of $\sqrt{2S^2+52S/3}$ exceeds one. Its value at one is $55/3-3\sqrt{58/3}<21/4$, proving (N).

For $R>2S+52/3$, the negative term in the first line of (M) absorbs all vertex contributions except the first, since
$$
3(S-1)\cdot2/75\le(7/50)(4/7)\sqrt{RS}.
$$
For the first use $W_0-7\le3J(P,P)$ with $P$ the first column projector. Keeping only the first gap in both slots of the commutator formula gives
$$
J(C,C)\ge \ell^4(R-S)^4 J(P,P).
$$
This works for the original weights, before any background subtraction. We have $(R-S)^4>6048(R-1)$. Indeed $(R-S)^4/(R-1)$ increases for $R>S\ge1$. At the lower endpoint it suffices that
$$
(S+52/3)^4>6048(2S+49/3).
$$
At $S=1$ this follows from $(55/3)^3>6048$, and the derivative of the difference is positive from there on. Thus $3(R-1)J(P,P)$ is bounded by a fraction strictly below one of the magnitude of the last term in (M). A positive multiple of $J(C,C)$ remains. The equality proof in Section 16 therefore applies in every case. This completes the extension.

## 20. A half-weight inequality on odd frames

**Theorem.** At Schmidt rank nine, on arbitrary qubit registers, the ordered value is the exact maximum and the maximizers form a single local Clifford orbit up to phase whenever
$$
2t^2\le \nu_7^2 .
$$
This proof uses Sections 15 and 16 directly. It also yields the conclusion of Section 19 independently of the scalar split there. The comparison includes the endpoint and all multiplicities allowed by the hypothesis.

Here is the main estimate in general dimension. Take an orthonormal frame of $2m+1$ columns, $m\ge2$. Weight every four-set containing the last column by $1/2$ and the other four-sets by one. For each specified leading column $i$, the weighted mass of the sets containing it satisfies
$$
W_i\le (m-1)(2m-1)/3. \tag{P}
$$
All masses use $H$ of Section 2. At $m=4$ this says $W_i\le7$. In particular the estimate concerns a fixed vector of the original frame, even if a different congruence is used at each skew Pauli.

### A local contraction inequality

Use the skew compression of Section 15. On the leading $2m$ coordinates choose a unitary congruence giving the two-form
$$
Z=\sum_{j=1}^m \sqrt{u_j}\,e_j\wedge f_j,\qquad 0\le u_j\le1.
$$
In each pair a special unitary transformation fixes its area form and can align the last column component with $e_j$. Thus we may write $v=\sum_j v_j e_j$. Such a transformation exists also at a zero pair, by choosing any orthogonal unit complement with the required determinant. As in Section 15,
$$
v_j=0\ \text{if }u_j=1,\qquad
\sum_{u_j<1}|v_j|^2/(1-u_j)\le1.
$$
Let $x$ denote the image of the designated leading basis vector in these coordinates. Set
$$
q=\sum_j u_j,\quad S_j=q-u_j,\quad
h_j=|\langle e_j,x\rangle|^2+|\langle f_j,x\rangle|^2 .
$$
The incident edge norm and the leading four-set norm are
$$
g=\|a_x Z\|^2=\sum_j h_j u_j,\qquad
D_x=\|a_x(Z\wedge Z/2)\|^2=\sum_j h_j u_j S_j .
$$
The last identity follows from orthogonality of the triples left after removing one leg of a full pair. The additional unweighted four-set norm is $R_x=\|a_x(v\wedge Z)\|^2$. We claim
$$
2D_x+R_x\le (m-2)g+q. \tag{Q}
$$

The $e$ and $f$ parts of $x$ give orthogonal contractions, one in the mixed sector and the other in the second exterior power of the $e$ space. Write $x_e=\sum_i c_i e_i$ and $x_f=\sum_i d_i f_i$. In the mixed sector, different surviving $f_j$ are orthogonal. With $v^{(j)}=v-v_je_j$, the squared norm is exactly
$$
\sum_j u_j\left(|c_j|^2\|v^{(j)}\|^2+
                 |\langle x_e,v^{(j)}\rangle|^2\right).
$$
Indeed contraction of $v^{(j)}\wedge e_j$ yields two orthogonal terms. Put $b_i=\min_{j\ne i}u_j$. We have $\|v^{(i)}\|^2\le1-b_i$, and weighted Cauchy-Schwarz gives
$$
|\langle x_e,v^{(j)}\rangle|^2\le\sum_{i\ne j}(1-u_i)|c_i|^2 .
$$
Hence an upper coefficient of $|c_i|^2$ is $u_i(1-b_i)+(1-u_i)S_i$. The coefficient on the right of (Q) after subtraction of $2D_x$ is
$$
K_i=(m-1)u_i+S_i-2u_iS_i .
$$
The difference is $u_i(m-2+b_i-S_i)\ge0$, since the other $m-2$ entries are at most one.

In the second sector the contracted form is, up to sign, $v\wedge\sum_i\sqrt{u_i}\,\overline{d_i}e_i$. Its squared norm is at most $\|v\|^2\sum_i u_i|d_i|^2$. For each $i$ we have $\|v\|^2\le1-\min(u_i,b_i)$. If $u_i\ge b_i$, the preceding upper coefficient suffices. If $u_i<b_i$ and $u_i\le1/2$, then $K_i\ge(m-1)u_i$. For $u_i<b_i$ and $u_i>1/2$, using $S_i\le m-1$ gives $K_i\ge(m-1)(1-u_i)\ge u_i(1-u_i)$. This accounts for the cross terms between distinct pairs even for complex $x$. It proves (Q).

### Summation and equality

The left side of (Q) is twice the incident squared norm with half weight on sets using the last column. Before congruence $g$ is the sum of the $2m-1$ leading edge squares through $i$, and $q$ is the sum over all leading edges. The bracket of Section 2 therefore gives
$$
[g]=2m-1,\qquad [q]=m(2m-1),\qquad 3W_i=[D_x+R_x/2].
$$
The change of basis was made jointly on $Z,v,x$, so these are the brackets for the original incidence, with no averaging over the choice of vertex. Taking brackets proves (P).

For rank nine a decrease from $1/2$ to $\tau$ can only decrease the incidences. Section 15 supplies $X\le14$, $V_{ij}\le3$ and the triple bound. With (P), all the terms needed in (K) have the correct signs. The defect $J(C,C)/1152$ in the scaled excess from Section 16 is untouched. The marginal and residual-unitary arguments there apply on both registers and prove the equality assertion. In particular no derivative at a repeated eigenvalue has been used.

There is a limitation to this estimate. In (Q) at $m=4$ take three full pairs, one zero pair and $v$ a unit vector in the zero pair. For $x=v$ one has $g=D_x=0$ and $q=R_x=3$. Thus the coefficient of $R_x$ in this pointwise inequality cannot be increased. This is an obstruction to this particular estimate. It is not a counterexample to the rank-nine conjecture.

## 21. A two-register test at every amplitude ratio

There is a separate exclusion for general rank-nine frames, including the regime $t^2>\nu_7^2/2$. For a nine-column isometry $U$ in its original register set
$$
a(U)=\max_{\epsilon_s=-1}\|U^*W_s\bar U\|_{\rm op}^2 .
$$
This number lies between zero and one and is independent of the basis of the support. A change of basis acts by unitary congruence.

**Theorem.** For any nine positive Schmidt amplitudes, if the two Schmidt frames satisfy
$$
a(U)+a(V)\le14/9 ,
$$
the moment is strictly less than the ordered value. One side with $a\le5/9$ suffices regardless of the other side. This tests competitors in the full orbit. The ordered state itself is outside this class.

**Proof.** Work first on a single register and take unweighted incidences. For one skew label write $Z$ for its entire nine-column compression in two-form notation. Define $q=\|Z\|^2$ in the exterior norm, $g_i=\|a_{e_i}Z\|^2$ and $h=\|Z\|_{\rm op}^2$ in the matrix norm. The sum of the four squared block singular values is $q$. By summing their six products, each value meets three partners of size at most $h$. Thus
$$
\|Z\wedge Z/2\|^2\le3hq/2 .
$$
Fix one coordinate $i$. Write $z=a_{e_i}Z$. If it vanishes, all incident contractions vanish. Otherwise remove the directions $e_i,z$ by orthogonal projection and call the remaining two-form $Y$. Then
$$
a_{e_i}(Z\wedge Z/2)=z\wedge Y,\quad
\|Y\|^2\le3h,\quad \|Y\|_{\rm op}^2\le h .
$$
Indeed wedge multiplication by $z$ removes the part of the residual form along $z$. The compression has dimension seven and at most three blocks. Consequently the incident squared norm is at most $3h g_i$. For a second coordinate $j$ put $p=|\langle e_j,z\rangle|^2$. The two terms of the next contraction are orthogonal since one contains $z$ and the other lies entirely off $z$. Its squared norm is at most
$$
3hp+g_i h(1-p/g_i)=h(g_i+2p)
$$
when $g_i>0$, and is zero otherwise.

Since $[q]=36$, $[g_i]=8$ and $[p]=1$, Section 2 gives simultaneous bounds
$$
X\le18a(U),\qquad W_i\le8a(U),\qquad V_{ij}\le10a(U)/3 .
$$
They hold also at the actual weights because all set masses are nonnegative. The arithmetic mean of the two single-frame bounds suffices for the state by Section 1. The excess estimate in Section 16 is affine in the incidences with nonnegative coefficients and retains both commutation defects. The averaged upper estimates under the hypothesis are at most $14,56/9,70/27$ respectively, so that the averaged criterion (K) holds.

Equality would force both marginals to be Clifford diagonal. Any coordinate support containing two distinct points has $a=1$. Use their nonzero difference for the translation and choose a modulation with binary pairing one against it. Under a Clifford transformation the skew Pauli family is permuted up to phase by congruence. To see this, for a Clifford $C$, $C^*\bar C$ is a Pauli up to phase because complex conjugation does not change the induced permutation of Pauli labels. Indeed a Clifford fixing each label acts by a character of signs, which is conjugation by a Pauli by nondegeneracy of the symplectic form, and the remaining scalar follows by irreducibility. Thus $C^*W_s\bar C$ is a Pauli up to phase, and skew symmetry is preserved. Consequently both $a$ values would equal one, a contradiction.

### Size of the excluded set

For one Haar random nine-frame in dimension $D$, for any fixed skew Pauli and different columns $i,j$ the conditional vector $u_i$ given $u_j$ is uniform in the complex space $u_j^\perp$ of dimension $D-1$. The vector $W_s\bar u_j$ is a unit vector in this space by skew symmetry. Thus
$$
\Pr\{|u_i^*W_s\bar u_j|^2>c\}=(1-c)^{D-2},\quad 0\le c\le1 .
$$
For example, normalize independent complex Gaussians. The squared moduli before normalization are independent exponentials, and conditioning on their sum except the first gives the formula by the exponential Laplace transform. The squared largest singular value is at most the sum of the 36 squared upper-triangular entries by skew pairing. A union bound gives
$$
\Pr\{a(U)>5/9\}\le36D^2(1-5/324)^{D-2}.
$$
This is less than one already at $D=2048$ and decays exponentially. This measure estimate concerns randomly chosen supports. It does not control an optimizing sequence chosen near a coordinate support.

## 22. A remaining gap bound

For an arbitrary pair of frames write $b$ for the unweighted last-vertex mass in one frame, $B_i$ for the mass through that vertex and $i$, and $B_{ij}$ for the mass through it, $i,j$. The proof of Section 21 gives $b\le8$ and $B_i\le10/3$, and triple completion gives $B_{ij}\le1$. Put $\gamma=(t^2/\ell-1/2)_+$. Subtract the incidences at weight one half in the upper bound of Section 16. With its notation the positive part of the excess is bounded above in homogeneous units by
$$
96\gamma\left(
8M+14\ell^4+\frac{35}{6}\ell^3\sum_{i<7}d_i
+\frac{\ell^2}{4}\sum_{i<j<7}(7d_i d_j-\lambda_{ij})
\right).
$$
Indeed the increases in $X,W_i,V_{ij}$ are at most $\gamma b,\gamma B_i,\gamma B_{ij}$ and all their multipliers are nonnegative. The bound is common to both frames, so the arithmetic mean gives the same bound for the joint score. The incidence formula behind this estimate may also be used before replacing the masses by constants. Near the threshold it proves a linear upper bound on a possible advantage, not positivity of that advantage.

In summary, to beat the ordered state would require $t^2>\ell/2$ and a pair of supports with $a(U)+a(V)>14/9$ as well as failure of the other applicable comparisons. We have no proof that the remaining set of competitors is empty.

## 23. An extension beyond half for each leading spectrum

Use the notation of Section 16 and put
$$
k=M+7\ell^4/4,\quad
B=k+\frac74\left(\ell^3\sum_{i<3}d_i+
             \ell^2\sum_{i<j<3}d_i d_j\right),\quad
\gamma=(\tau-1/2)_+ .
$$
**Theorem.** For arbitrary registers the value and equality conclusions of Section 20 hold also when
$$
\gamma B\le t^8/120000. \tag{R}
$$
Thus for every fixed positive leading spectrum one can go strictly past one half. For instance the interval extends at least to $1/2+\ell^4/(1920000B)$. The increment depends on the leading spectrum and can be small. There is a second test. If the unweighted four-set mass of each support is at most fourteen, the comparison and equality argument for those frames hold whenever $2\gamma B\le k$.

### The unweighted mass of an odd-dimensional support

Let $P$ be the rank-nine support projection on one side. Write $T_9=\operatorname{tr}(H\Lambda^4 P)$ and $j=J(P,P)$. We claim
$$
T_9-14\le\min(4,605j^2)\le 50j . \tag{S}
$$
The first bound of four is Section 21. For the other, take the Pauli labels with leakage $\lambda_P(W_s)<1/2$ as defined in Section 5. They commute in pairs by the odd-rank leakage inequality there. Extend them to a maximal commuting family and make it diagonal by a Clifford. Both the mass and $j$ are invariant, since conjugation preserves the fourth tensor projector and the symplectic pairing. For $f_s=\operatorname{tr}(P W_s)$,
$$
2j=D^{-1}\sum_s f_s^2\lambda_P(W_s).
$$
Thus the squared Hilbert-Schmidt norm of the off-diagonal part of $P$ is at most $4j$. Indeed all Pauli coefficients outside the maximal commuting family have leakage at least one half. If $P_0$ projects onto the nine coordinates with largest diagonal entries, then
$$
\|P-P_0\|_2^2=2(9-\operatorname{tr}(PP_0))\le 8j .
$$
Here the sum of the nine largest diagonal entries dominates the sum of the squares of all entries on the diagonal, by maximizing the dot product with weights in $[0,1]$ of sum nine.

Split $H$ in the coordinate wedge basis into its diagonal $H_0$ and the remainder. The diagonal contribution is at most fourteen for every $P$. In detail sample a nine-set $A$ with probability $\det P_{A,A}$. These are the squared coordinates of a unit volume of the support. The probability of containing a given set $I$ of up to nine points is $\det P_{I,I}$, obtained by contracting this volume successively with its coordinate vectors. Equivalently the norm squared of that contraction is the Gram determinant of their projections into the support. Thus the diagonal contribution is the expected number of planes in $A$. Sorting its indicator by the displacement argument of Section 11 gives at most fourteen, since the initial nine points consist of a three-space and one further point.

Every off-diagonal entry of $H$ joins disjoint parallel planes. For **any** diagonal operator $P_0$ this gives
$$
\operatorname{tr}((H-H_0)\Lambda^4 P)
=\operatorname{tr}((H-H_0)\Lambda^4(P-P_0)).
$$
Indeed each contributing minor uses disjoint row and column sets. On every unit simple wedge the quadratic forms of $H$ and $H_0$ are both between zero and one, by Section 3 and the coordinate description. Diagonalize the Hermitian difference $E=P-P_0$. The absolute value on the right is at most the fourth elementary symmetric function of its singular values. For the nine-coordinate choice, $E$ has rank at most eighteen. With zeros appended, that symmetric function is at most
$$
\binom{18}{4}\left(\frac{\|E\|_2^2}{18}\right)^2
\le\binom{18}{4}(8j/18)^2\le605j^2 .
$$
For nonnegative numbers the elementary symmetric mean is maximized at equal arguments of fixed sum, by averaging two at a time, and the root mean square dominates the mean. This proves (S), including its last inequality by taking a geometric mean.

### Applying the reserved commutator estimate

Assume $\tau\ge1/2$. In one frame write $\delta=14-X_{1/2}\ge0$, where the subscript indicates the weight on the last point. As before let $b$ be the unweighted mass through the last point. Then
$$
b/2=T_9-14+\delta\le50j+\delta.
$$
In the Section 16 upper bound on the excess divided by 96, start at weight one half for the incidences only, leaving the genuine commutator in place. The constant and Pfaffian terms give $-k\delta$, and the other incidence differences are nonpositive by Section 20. Each set counted in $b$ contains only three leading labels. Its sum of increments and its sum of pair products are bounded by those for the first three. Dropping the nonnegative probe subtractions in the increase gives the upper bound
$$
-k\delta+\gamma B b-J(C,C)/1152
\le (2\gamma B-k)\delta+100\gamma B j-J(C,C)/1152 .
$$
Keeping the final gap $t^2$ to zero in each slot of the commutator formula of Section 5 gives $J(C,C)\ge t^8 j$. Under (R), $2\gamma B\le k$ and $100\gamma B j\le J(C,C)/1200$. A strictly positive multiple of the commutator is left. For the second test use $b/2\le\delta$ directly. In both cases apply the frame average and the equality argument of Section 16. This proves the theorem.

## 24. Supports close to a stabilizer code

Here are two applications of the second test of Section 23. First, if the nine-space contains six distinct vectors of one stabilizer basis, take their coordinate projection as $P_0$ in that basis. The difference has rank three, so the disjoint minors contribute zero. Second, let $R$ project onto any eight-dimensional stabilizer code, and put
$$
u=\operatorname{tr}(R(I-P)).
$$
We have the quantitative implication
$$
0\le u\le1/1024\quad\Longrightarrow\quad T_9\le14-u/8 . \tag{T}
$$
Thus exact containment is unnecessary for the second test. For example it applies to the completely flat spectrum throughout this neighborhood on both sides.

To prove (T), use a Clifford to make $R$ a coordinate three-space. We first check that every nine-set with fourteen planes contains a three-space. The average number through a point is $56/9>6$, so choose a point on at least seven planes and translate it to zero. The eight other points have at least seven zero-sum triples. A point of this eight-set has degree at most three. At degree three the six paired neighbors have sum equal to the point itself. Hence its unique unpaired neighbor equals the sum of the entire eight-set. There are at least six degree-three points since the degree sum is at least 21. Their common unpaired neighbor has degree zero, since it has at most one possible partner left. The other seven points consequently have degree three. Together with zero they are closed under addition, as claimed.

Use the random nine-set in the proof of (S). Let $N$ be the number of missing coordinates of $R$. Then $\mathbb E N=u$ and $\mathbb E N(N-1)\le u^2$. Indeed a pair is missing with probability $(1-P_{ii})(1-P_{jj})-|P_{ij}|^2$ by inclusion and exclusion. Thus $\Pr(N=1)\ge u-u^2$. With exactly one missing coordinate there are seven points of the original three-space and only two outside it. No other three-space can fit, since two distinct ones share at most four points. The diagonal contribution is at most $14-u+u^2$.

For the off-diagonal term use $E=P-R$. A unit vector of the support perpendicular to the code is an eigenvector of eigenvalue one. After removing that one singular value at most sixteen remain, of squared sum $2u$ because $\|E\|_2^2=1+2u$. The bound by the fourth elementary symmetric function now gives at most
$$
\binom{16}{3}(u/8)^{3/2}+\binom{16}{4}(u/8)^2
\le25u^{3/2}+29u^2 .
$$
Adding the estimates proves (T), since $25/32+30/1024<7/8$. These support tests and (R) do not decide the general rank-nine problem.

## 25. A uniform interval above one half

**Theorem.** At Schmidt rank nine the ordered moment is maximal on arbitrary qubit registers, with precisely the orbit of Section 16 as the equality set, if
$$
100000 t^2\le50001\nu_7^2 .
$$
There is no upper bound on any of the ratios among the leading eight amplitudes. This statement strengthens the range of Section 23. We do not assert sharpness of this threshold.

We explain two points needed for uniformity. The Pfaffian estimate has a loss proportional to the incidence at the ninth point, even when the leading eight-space is close to a stabilizer code. Also, terms with large leading weights can be grouped before using the commutator. This allows rotations inside a leading space without assuming its individual vectors are stabilizer vectors.

Use homogeneity to set $\ell=1$. Then $p_0\ge\cdots\ge p_7=1$, $d_i=p_i-1$ for $i<7$ and $M=(\prod_{i<8}p_i)^{1/2}$. It remains to consider
$$
\tau=t^2=1/2+\gamma,\qquad 0\le\gamma\le1/100000.
$$
Let $b$ denote the unweighted four-set mass through label eight, $X_0$ the internal mass on the first eight, $X_\tau=X_0+\tau b$ and $D_8=14-X_0$. In this section $D$ without a subscript is the register dimension. Thus $X_{1/2}\le14$.

### A sharper near-code test

We first show
$$
D_8\le1/16 \quad\Longrightarrow\quad T_9=X_0+b\le14. \tag{U}
$$
Let $P$ project onto the leading eight-space. Use $q$ for the sum of the four squared block singular values at a skew label, without the ninth point. Then $[q]=28$. The sum of the six pair products is at most $3q^2/8$, so $[q^2]\ge8X_0$. Put $f_a=\operatorname{tr}(P W_a)$, $h_a=\operatorname{tr}(P W_a P W_a)$ and $A=D^{-1}\sum_a f_a^4$. The transform calculation before (B) gives
$$
4[q^2]=A-D^{-1}\sum_a f_a^2 h_a\le7A/8 .
$$
Here $h_a\ge f_a^2/8$ by Cauchy-Schwarz on the eight-space. Thus $512-A\le(256/7)D_8$.

The labels with $f_a^2>32$ commute. Indeed for two anticommuting involutions the sum of the two squared expectations in $P/8$ is at most one. Make a maximal commuting extension diagonal by a Clifford. Since $D^{-1}\sum_a f_a^2=8$, the squared off-diagonal norm of $P$ is at most $(512-A)/32$. Let $R$ project onto its eight largest diagonal positions and write $e=\operatorname{tr}(R(I-P))$. By the diagonal argument of Section 23,
$$
e\le 8D_8/7\le1/14 .
$$
Use the volume sample and the disjoint-minor argument of that section for $P$ and $R$. The off-diagonal contribution to $X_0$ is at most $\binom{16}{4}(e/8)^2\le29e^2$, since $\|P-R\|_2^2=2e$. With probability at least $1-e$ the sample equals the eight chosen points. If those points do not form a three-space they have at most thirteen planes. Indeed fourteen planes would complete every triple within the set and force closure under addition after translation to zero. Thus $D_8\ge1-e-29e^2>1/16$ in that case, a contradiction.

Now the chosen points form a three-space. With probability at least $e-e^2$ exactly one is missing, by the factorial moment calculation of Section 24. The sample then has seven planes, since the replacement lies outside the flat. Consequently
$$
D_8\ge 7e-36e^2\ge 4e,\qquad e\le1/64.
$$
For the entire nine-space the corresponding loss $u$ relative to $R$ satisfies $u\le e$. Improve the diagonal loss in Section 24 to $4(u-u^2)$. With just one point missing, seven points remain on the flat and two are outside it. There are seven internal planes. A plane using both outside points must use one of at most three disjoint pairs of the seven, since the binary difference is prescribed. No other plane is possible. All other samples still have at most fourteen planes. With the same disjoint-minor estimate as in (T) this proves
$$
T_9\le14-4u+25u^{3/2}+33u^2\le14,\qquad 0\le u\le1/64.
$$
The last inequality uses $25/8+33/64<4$. This proves (U).

### A loss for the maximal Pfaffians

In the notation of Section 15 let $F_\tau$ denote the Euclidean norm of the nine maximal Pfaffians when just the last index is scaled by $\sqrt\tau$. Set
$$
R_s=\sum_j\|v_j\|^2\sum_{i\ne j}u_i,\qquad [R_s]=3b .
$$
Here subscripts $s$ index skew Pauli labels and $q=\sum u_i$ refers to the leading block. We prove
$$
2[F_\tau]-14\le(-1/1000+4\gamma/3)b . \tag{V}
$$
At a single label, expanding the top divided wedge power gives
$$
F_\tau^2=\prod_i u_i+\tau\sum_j\|v_j\|^2\prod_{i\ne j}u_i .
$$
Put $h=\min u_i$ and let $y$ be the average of the other three values. By the simplex constraint of Section 15 both sums involving $v$ are bounded by placing its allowed mass at a smallest block. Indeed both $(1-u_j)\sum_{i\ne j}u_i$ and $(1-u_j)\prod_{i\ne j}u_i$ are largest there, by comparing any two choices without division. Hence $R_s\le3(1-h)y$ and $F_{1/2}^2\le(1+h)y^3/2$. Since $q=h+3y$,
$$
q^2-16F_{1/2}^2
\ge y^2((h+3)^2-8(1+h))
=y^2(1-h)^2\ge R_s^2/9 .
$$
Also $\prod_{i\ne j}u_i\le q(\sum_{i\ne j}u_i)/9$ by the arithmetic-geometric mean inequality and $\sum_{i\ne j}u_i\le3$. Taking the tangent of the square root at $q^2/16$ gives
$$
F_\tau\le q/4-R_s^2/(72q)+2\gamma R_s/9 .
$$
At $q=0$ use zero for the fraction. By the bracket Cauchy-Schwarz inequality,
$$
2[F_\tau]\le14-b^2/112+4\gamma b/3 .
$$
This proves (V) for $b\ge3/25$. For $b<3/25$, either (U) gives $D_8\ge b$, or $D_8>1/16$. In both cases $D_8-b/2\ge b/48$. Now use $2[F_\tau]\le X_\tau$ from Section 15. This proves (V) for every frame.

## 26. Grouping the large coefficients

We complete the uniform theorem. In this section put $J_r=J(F_r,F_r)$ for the leading rank-$r$ projection. The letter $b$ still denotes the unweighted mass through the last label. Define
$$
A_i=7-W_i(1/2),\qquad A_{ij}=3-V_{ij}(1/2).
$$
Parentheses indicate the incidence weight on the last label. Write $B_i,B_{ij}$ for the corresponding unweighted incidences also containing the last label. Thus a vertex or pair excess at the actual weight is $\gamma B_i-A_i$ or $\gamma B_{ij}-A_{ij}$. Denote these by $E_i,E_{ij}$. All the $A$ and $B$ quantities are nonnegative.

### Bounds for groups

We will use the following three estimates.

1. $E_0\le252\gamma J_1$ and $E_{0j}\le96\gamma J_1$.
2. $E_{01}\le72\gamma J_2$. For any other leading index $j$, if two positive weights have ratio at most five in either direction and maximum $w$, then the weighted sum of $E_{0j},E_{1j}$ is at most $72w\gamma J_2$.
3. On the three pairs within the first three indices, with positive weights of maximum $w$ and largest to smallest ratio at most twenty, the weighted sum is at most $192w\gamma J_3$.

To prove these, first vary one specified leg $x$ of an incidence while holding the other eight columns fixed. In the definition of $A$ replace the constant by $7\|x\|^2$ or $3\|x\|^2$ respectively. These are positive semidefinite forms on the entire ambient space. Indeed project the other columns off a unit $x$ and use the nested spaces argument of Section 19 for $W_{1/2}=(H_7+H_8)/2$, with Section 20 for the orthonormal frame. For a pair project the other columns off both legs and use nested spaces of dimensions six and seven, with the extra factor given by the squared norm of the pair wedge, at most one. Section 15 gives the required pair bound. A vanishing pair wedge gives zero incidence directly.

On the unit ball $B$ is at most $7/2$ for a vertex and one for a pair, by double counting and triple completion, respectively. On a scalar multiple $v$ of a stabilizer vector $B(v)\le2A(v)$, by the unweighted vertex and pair bounds of Section 18. For vectors not orthogonal to the other legs use the same contraction argument with just the full residual space. Thus by two triangle inequalities
$$
\sqrt{B(x)}\le\sqrt{2A(x)}+
(\sqrt{2\|A\|_{\rm op}}+\sqrt{\|B\|_{\rm op}})\|x-v\|.
$$
Squaring gives $B(x)\le4A(x)+K\|x-v\|^2$ with $K=63$ for a vertex and $K=24$ for a pair.

For odd $r=1,3$, the leakage argument of Section 23 works with $r$ in place of nine. There is a coordinate projection in a stabilizer basis with squared distance at most $8J_r$ from $F_r$. For $r=1$ the squared distance to the line is at most $4J_1$, which proves the first estimates. For $r=3$ choose an orthonormal basis of the leading space close to the three specified coordinate vectors, with sum of squared vector distances at most $8J_3$. Indeed the polar alignment gives $2\sum(1-\cos\theta_i)\le2\sum\sin^2\theta_i$ in principal angles, also when a cosine vanishes.

For $r=2$ use Section 7. If $\kappa'\ge4/25$, then $J_2\ge2/25$ and $B_{ij}\le1$ already suffices for both bounds in part 2. Otherwise the two-dimensional code found there has volume overlap $c_0>47/50$ with the given pair and $\kappa'\ge16c_0(1-c_0)/5$. Since each of the two principal cosines is at least their product $c_0$, polar alignment to a stabilizer basis of the code costs at most
$$
4(1-c_0)\le3J_2 ,
$$
using $\kappa'\le2J_2$ from Section 5.

For each of the groups of pairs in parts 2 and 3 the **unweighted sums over the group** of $A$ and $B$ are invariant under these basis changes. Indeed in the four-form basis the number of selected legs among a fixed leading subspace is a scalar on each exterior degree in that subspace. For the internal pairs use the binomial coefficient of that number taken two at a time. For the pairs to a common external index use the number itself times the indicator of that index. These operations also commute with the indicator of the last index. They give precisely the indicated sums by taking traces against the compressed $H$.

For weights between $w/L$ and $w$, bound the weighted excess by
$$
w\left(\gamma\sum B-L^{-1}\sum A\right).
$$
In this expression change the basis as above. Since $4\gamma\le1/L$ for $1\le L\le20$, only the squared vector distances remain. For the three internal pairs use the average of the two leg bounds on each pair. Each squared distance occurs with total coefficient one. For two pairs to an external index use the aligned leg in each, and for a single internal pair either leg. This proves the group estimates. No spectral basis has been changed inside a weighted trace.

### Allocation of the coefficients

Write $c_{ij}=d_i d_j-\lambda_{ij}/7$. The estimates of Section 16 give
$$
(5/7)d_i d_j\le c_{ij}\le d_i d_j .
$$
By Sections 15 and 16 the single-frame excess divided by 96 is at most
$$
M(2[F_\tau]-14)+\frac74\left(X_\tau-14+
\sum_{i<7}d_i E_i+\sum_{i<j<7} c_{ij}E_{ij}\right)
-\frac{J(C,C)}{1152} . \tag{W}
$$
We allocate some of the vertex and pair terms to the preceding group bounds. All remaining terms inside the parentheses, including $X_\tau-14$, together contribute at most $54\gamma M b$. For this count use $X_\tau-14\le\gamma b$ and replace every remaining $E$ by $\gamma B$. Each set counted in $b$ then contributes at most three vertex and three pair terms.

If $p_0 p_1\le18M$, allocate nothing. On a triple of leading labels $i,j,k$ the coefficient including the constant is at most
$$
1+d_i+d_j+d_k+d_i d_j+d_i d_k+d_j d_k
\le p_i p_j+p_i p_k+p_j p_k\le54M.
$$
Here one may put $d_7=0$. Otherwise $p_0p_1>18M$, so $p_0p_1>324$. We use the following cases.


**Case 1.** If $p_0\ge2p_1$, allocate the vertex zero and all its pairs to part 1, subject to a possible transfer below. Their cost is at most $540\gamma p_0^2 J_1$, since $252p_0+6\cdot96p_0p_1\le540p_0^2$. The only other pair which could exceed $18M$ is $12$, since $p_1p_3\le M$ and $p_1\le M$. If $p_1p_2\le18M$, the remaining coefficient per triple is at most $(1+3+18+2)M$.

**Case 2.** Still in the preceding case, if $p_1p_2>18M$, then $p_2>324p_3$ since $(p_1p_2/M)^2\le p_2/p_3$. Transfer the weight $c_{12}$ from pair $02$ to a common group with pair $12$, meaning that both pairs receive weight $c_{12}$ in that group. If $p_1\ge2p_2$, use part 2 on this group. Its cost is at most $72\gamma p_1^2J_2$. If $p_1<2p_2$, include pair $01$ with the same weight, subtracted from its allocation to part 1, and use part 3 at cost at most $384\gamma p_2^2 J_3$. These subtractions are allowed because $d_0\ge2d_1\ge2d_2$ and $c_{01},c_{02}\ge c_{12}$. The unused weights at $01,02$ remain with part 1. Outside these groups the bound per triple is at most $7M$.

**Case 3.** If $p_0<2p_1$ and $p_1\ge2p_2$, allocate pair $01$ and the group $02,12$ to part 2. If $d_2=0$ omit the group, since its two weights vanish. Otherwise the ratio in that group is below five by $d_0\le3d_1$ and the bounds on $c_{ij}$. The cost is at most $288\gamma p_1^2 J_2$. Here $p_1^2>162$.

**Case 4.** If $p_0<2p_1$ and $p_1<2p_2$, then $324<(p_0p_1/M)^2\le8p_2/p_3$. Thus $p_2>40$ and $p_2>2p_3$. Use part 3 on the first three pairs. Their largest to smallest weight ratio is below twenty, since $p_0<4p_2$ and $d_0/d_2<5$. The cost is at most $1536\gamma p_2^2 J_3$.

In the last two cases the unallocated vertex weights are at most $2M$ and so are the unallocated pair weights because $p_0p_3/M\le\sqrt{p_0/p_1}$. The coefficient per triple is at most $13M$. This finishes the count.

In all cases a charge to rank $r$ uses a genuine gap $p_{r-1}-p_r\ge p_{r-1}/2$. For the three ranks the costs are at most $\gamma K_r p_{r-1}^2 J_r$ with $(K_1,K_2,K_3)=(540,288,1536)$, each used at most once. Whenever charged, $p_{r-1}^2$ exceeds $324,162,1600$ respectively. Consequently
$$
(7/4)\gamma K_r p_{r-1}^2
\le (p_{r-1}-p_r)^4/1600 .
$$
Indeed $(7/4)16\cdot1600 K_r/100000$ is less than the corresponding lower bound in each case. Section 5 gives $J(C,C)\ge\sum_r(p_{r-1}-p_r)^4J_r$ by keeping just the indicated diagonal gap terms.

Finally (V) and (W) give the upper bound
$$
M b\left(-1/1000+(4/3+7\cdot54/4)\gamma\right)
-\left(1/1152-1/1600\right)J(C,C)\le0 .
$$
Both coefficients of loss are strictly positive. The mean of the estimates on the two registers proves the value comparison. Equality forces both commutation defects to vanish, so Section 16 proves the orbit conclusion including all ties. This proves the uniform theorem. The argument is analytic and does not assume that the unweighted nine-space mass is always at most fourteen.

## 27. Removing a nearly fixed qubit

The following test is independent of the uniform interval in Sections 25 and 26. All traces of projections here are unnormalized. For a rank-nine projection $P$ write $T(P)=\operatorname{tr}(H\Lambda^4 P)$.

**Theorem.** Let $R$ project onto a sixteen-dimensional stabilizer code. If
$$
\operatorname{tr}(P(I-R))\le 29/100 ,
$$
then $T(P)\le14$. The ordered maximum and equality orbit therefore hold for the flat rank-nine spectrum against frames satisfying this condition on both registers. More generally, under the same support tests the conclusions hold for $2\gamma B\le k$ with the constants of Section 23. One can use different codes on the two sides.

### One projection step

Consider a Pauli half-space with projection $E$ and let $e=\operatorname{tr}(P(I-E))\le29/100$. Its image of the nine-space has dimension nine, since a lost direction would cost at least one. After a Clifford change put the first qubit of this half-space equal to zero. Let $P'$ denote the projection onto the image with that qubit removed. We prove
$$
T(P)\le\max(14,T(P')) . \tag{Y}
$$
Choose principal vectors for the cut, writing an orthonormal basis of the original nine-space as
$$
u_i=\sqrt{1-\delta_i}\,a_i+\sqrt{\delta_i}\,b_i,\qquad
\sum_i\delta_i=e .
$$
The two orthonormal lists $a_i,b_i$ belong to the zero and one halves, respectively. Complete the second list arbitrarily at zero coefficients. Both halves have dimension at least sixteen. Put $p=\sum_{i<j}\delta_i\delta_j$. The case $e=0$ follows from the plane description of $H$.

Write $x_J$ for the score of the four $a$ vectors indexed by $J$ and $w=\sum x_J=T(P')$. The equality follows because planes inside the zero half have the same directions and parallelism there as in the smaller register. Put $W_i=\sum_{J\ni i} x_J$, $V_{ij}=\sum_{J\supset\{i,j\}}x_J$. Write $T_+$ for the summed squared norms after applying $F^*$ to the terms of the four-wedges using only $a$ vectors. Then
$$
T_+=\sum_J x_J\prod_{i\in J}(1-\delta_i),\qquad
w-T_+\ge\sum_i\delta_i W_i-\sum_{i<j}\delta_i\delta_j V_{ij}.
$$
This is the second inclusion-exclusion lower bound for a union of independent events. Deleting two labels leaves mass at most seven by Section 6. Hence
$$
W_i+W_j\ge w-7+V_{ij}.
$$
Multiply by $\delta_i\delta_j$ and sum over pairs. The left side is at most $e\sum_i\delta_i W_i$. Because $e\le1$, this gives
$$
w-T_+\ge (w-7)p/e .
$$
This step retains the pair incidence until after the union bound. It also works when almost all the leakage comes from one principal angle.

### The three possible sectors

Only terms with zero, two or four vectors from the one half survive. Indeed the binary sum on the first bit of every plane vanishes. A plane meeting both halves has a direction projecting onto the first bit. It cannot be parallel to a plane in a single half. Thus the terms with two such vectors are orthogonal after $F^*$ to the other two sectors. The zero and four sectors can interfere.

The squared norm summed over four-sets in the all-one sector is at most
$$
T_-\le \sum_{|J|=4}\prod_{i\in J}\delta_i\le p^2/6 .
$$
Here each simple unit wedge has score at most one and each four-set occurs six times in the square of the pair sum. In the mixed sector use the squared-norm inequality for a sum of six vectors. For a fixed selected pair $b_i,b_j$ discard the complementary factors $1-\delta_k$. The sum of scores over pairs from the other seven $a$ vectors is at most $7/2$ by triple completion. Thus the mixed squared norm is at most $6(7/2)p=21p$. Cauchy-Schwarz across the two pure sectors now gives
$$
T(P)\le w-(w-7)p/e+
        (21+2\sqrt{w/6}+p/6)p .
$$
For $w\le14$ the right side increases with $w$ since $p\le e^2/2$. At $w=14$ it is at most fourteen, because
$$
21+2\sqrt{14/6}+(29/100)^2/12 < 700/29 .
$$
For $w\ge14$ the function $(w-7)/e-2\sqrt{w/6}$ increases and the same numerical inequality gives the bound $w$. This proves (Y).

### Iteration and a necessary test for an excess

Make the code a coordinate subspace with all ancillary bits zero. At each step use one of those bits for $E$. The leakage outside that half is at most the leakage outside the code. Moreover projecting and renormalizing cannot decrease the overlap with the code. In the original coordinates
$$
EPE=\sum_i(1-\delta_i)|a_i\rangle\langle a_i|
\le\sum_i |a_i\rangle\langle a_i|,
\qquad R=ERE .
$$
Take the trace against $R$ and then remove the fixed bit. Iterating (Y) therefore gives the bound from the sixteen-dimensional case in Section 18. The equality assertion for the moment uses the positive reserve of Section 23. It does not require equality in the intermediate estimates for $T(P)$.

There is also a reduction without a prescribed code. If a nine-space has $T(P)>14$, remove any qubit corresponding to a nonidentity Pauli with $|\operatorname{tr}(PW_s)|\ge421/50$, using its more occupied half. The leakage is at most $29/100$. By (Y) the reduced mass cannot decrease. Iteration must end in dimension at least 32 and with every nonidentity Pauli below this threshold. At that point
$$
D^{-1}\sum_s\operatorname{tr}(PW_s)^4>504.
$$
Indeed use the four paired singular blocks of the full nine-column skew compression and let $q$ be the sum of their squared singular values counted once per block. As in Section 25, $[q^2]\ge8T(P)$ and the transform gives $4[q^2]\le(8/9)D^{-1}\sum_s\operatorname{tr}(PW_s)^4$, now using Cauchy-Schwarz in dimension nine. These are necessary conditions for an excess of the unweighted mass. The reduction does not preserve arbitrary Schmidt weights. It neither constructs a counterexample nor settles the remaining rank-nine comparison.

## 28. Exact total and vertex bounds on nine columns

The preceding sufficient tests can be strengthened. Two of the three incidence inequalities in Section 16 hold without any weight restriction.

**Theorem.** For every nine-dimensional subspace of a qubit register and every orthonormal basis of that subspace, take the four-set masses of Section 2 with weight one everywhere. Then
$$
T=\sum_J x_J\le14,\qquad W_i=\sum_{J\ni i}x_J\le7 .
$$
Both bounds are sharp on a coordinate three-space with one additional point. The second estimate applies to any specified unit vector in the subspace. Neither assertion uses a prescribed choice of Pauli basis for the nine vectors.

We prove these statements by induction on the register dimension $D$. Section 18 gives both at $D=16$. The key is to measure the terms split two and two across a Pauli cut as a single exterior product. The argument for a vertex uses the same representation while keeping track of the designated vector. We give all constants to distinguish the two cut thresholds.

### A Pauli with a large trace

Let $P$ project onto the nine-space. Write
$$
f_a=\operatorname{tr}(P W_a),\qquad A=D^{-1}\sum_a f_a^4 .
$$
For each skew label let $Z$ be the skew compression to the frame, with squared block singular values $u_1,\ldots,u_4$ counted once, padding with zeros. Put $q=\sum u_i$. With the bracket of Section 2,
$$
[q]=36,\quad [1]=D-1,\quad
4[q^2]=A-D^{-1}\sum_a f_a^2\operatorname{tr}(P W_a P W_a)\le8A/9 .
$$
The equality is the character transform in Section 2. The inequality follows by Cauchy-Schwarz on the nine-space. If $T>14$, then $3T\le3[q^2]/8$ by the sum of the six pair products. Consequently $A>504$.

If $W_i>7$, let $g=\|a_x Z\|^2$ where $x$ is the specified coordinate in the frame. Here and below the norm of a skew form counts each pair once. In block coordinates let $h_j$ be the squared length of $x$ in block $j$. They sum to at most one and $g=\sum h_j u_j$. As in Section 20,
$$
\|a_x\phi(Z)\|^2=qg-\sum h_j u_j^2\le qg-g^2.
$$
Hence $[qg]>21+[g^2]$, with $[g]=8$ and $0<[g^2]\le8$. For $c=0$ or $3/10$, Cauchy-Schwarz gives
$$
[q^2]>\frac{(21-8c+8)^2}{8}+72c-(D-1)c^2 .
$$
Indeed $(21-8c+y)^2/y$ decreases for $0<y\le8$, so the weakest bound uses $y=8$. Thus $A>473$ in all dimensions and $A>482$ at $D=32$.

We next justify the cut thresholds. For $D\ge64$, if all nonidentity traces have modulus at most $v$, Parseval gives
$$
A\le 6561/D+(9-81/D)v^2 .
$$
At $v=7$ this is less than 504, and at $v=34/5$ it is less than 473.

For $D=32$, suppose all nonidentity squared traces are at most $a_*=49$ or $1156/25$, respectively. They have sum 207. Denote their two largest values by $a\ge b$. If $b\le81/2$ then
$$
32A\le6561+a_*^2+(207-a_*)81/2 .
$$
The expression for the first trace is convex as a function of $a$, and the endpoint $a_*$ dominates zero. If $b>81/2$, the two Pauli labels commute by the expectation inequality in $P/9$. For every label outside their binary span, its squared trace is at most $81-b$. For an anticommuting pair this follows immediately. For a third commuting generator choose all three signs to have positive traces. The joint positive space has dimension four, so the sum of the three negative-space traces against $P$ is at least five. The three absolute Pauli traces therefore sum to at most seventeen. In particular the third is at most $17-2\sqrt{81/2}<5$, which suffices since $b\le49$.

There is one further nonidentity label in the span. Its squared trace is at most $b$. Maximizing the convex expression $t^2-(81-b)t$ on $0\le t\le b$ uses the endpoint $b$. Enlarging $a$ to $a_*$ in the same expression gives
$$
32A\le6561+a_*^2+2b^2+(207-a_*-2b)(81-b).
$$
This is convex in $b$, so it suffices to use $81/2$ and $a_*$. After division by 32 the bounds in the two cases are less than 504 and 482 respectively. This completes the dimension check.

Thus a violation of the total bound gives a nonidentity Pauli with absolute trace greater than seven. A violation of the vertex bound gives one with absolute trace greater than $34/5$. Write $E$ for the projection onto its more occupied half. In the respective cases
$$
e=\operatorname{tr}(P(I-E))<1,\qquad e<11/10 .
$$

### Normalization across a cut

Make this Pauli the first coordinate sign by a Clifford. Let $U_+,U_-$ be the two row blocks of the original nine-frame, maps into a common space of dimension $d=D/2$. Put
$$
L=U_-^*U_-,\qquad U_+^*U_+=I-L,\qquad
p=\operatorname{tr}(\Lambda^2 L).
$$
Thus $0\le L\le I$, $\operatorname{tr}L=e$, and $p$ is the second elementary symmetric function of its eigenvalues. For each skew Pauli $W_s$ in dimension $d$, write
$$
A_s=U_+^*W_s\overline{U_+},\qquad B_s=U_-^*W_s\overline{U_-}.
$$
In the rest of the cut calculation use brackets in dimension $d$, with multiplier $2/d$. Omit the subscript $s$ on forms. For $C$ equal to the identity or contraction by a fixed unit vector $x$ in the nine-frame, the score, respectively total or incident at $x$, is
$$
\frac13\big[\|C(\phi(A)+\phi(B))\|^2\big]
+\big[\|C(A\wedge B)\|^2\big]. \tag{Z}
$$
In (Z) the letters $A,B$ stand for the two skew forms. The earlier scalar fourth moment $A$ is no longer used.

Here is a normalization check. In the decomposition by first bit, the sectors with odd occupancy in either half vanish by modulation. The two pure sectors pair through the same lower-dimensional $H$, by the parallel-plane formula. On the sector with two in each half identify the space with the tensor product of the two second exterior powers. The invariant projector is the projection onto the vectors $E_s\otimes E_s$ of Section 2 in dimension $d$. Indeed the lower Pauli actions require equal characters, and swapping the halves acts with sign $(-1)^4=1$ there. The multiplier of the projector in $H$ is $D/4=d/2$. Pulling a tensor back to the frame gives the wedge of the two compressed forms divided by $d/2$. This proves the coefficient $2/d$ for the mixed term. The summands apply to a specified original vector as well, because the pullback precedes contraction. Completeness of the skew basis gives
$$
[\|B\|^2]=p,\qquad \|B\|^2\le p
$$
where the pointwise bound follows by diagonalizing $L$ and bounding the squared modulus of each normalized matrix entry by one.

### Induction for the total

Suppose the total bound fails. The cut above has $e<1$. If $e=0$ induction suffices. Otherwise the pure positive term $T_+=[\|\phi(A)\|^2]/3$ is bounded using the projected nine-space of Section 27, whose mass $w$ is at most fourteen by induction. That section's pair-weighted deletion argument gives
$$
T_+\le w-(w-7)p/e\le14-7p/e .
$$
The second inequality uses $p/e\le e/2$. We sharpen the estimate on the other sectors.

Put $q_A=\|A\|^2$ and $q_B=\|B\|^2$. The pointwise inequality
$$
\|A\wedge B\|^2\le(3/2)q_A q_B
$$
holds on nine coordinates. In a unitary block basis for $A$, split $B$ into its four full-pair coefficients $b_j$ and the remaining edges. The latter yield orthogonal images of squared norm at most $q_A$ times their respective squared coefficients. Indeed an output retains the unique full pair and the two endpoints of its incomplete pairs, possibly including the unpaired coordinate. On the full-pair sector write $a_j$ for the nonnegative block entries of $A$. The squared norm there equals
$$
q_A\sum_j |b_j|^2+\left|\sum_j a_j b_j\right|^2-2\sum_j a_j^2|b_j|^2 .
$$
The squared sum is at most four times the last sum without its factor two. Its remaining half is bounded by $q_A\sum |b_j|^2/2$ by Cauchy-Schwarz. Also $\|\phi(A)\|^2\le3q_A^2/8$, and likewise for $B$. Thus (Z) gives
$$
T\le T_++(7/4)[q_A q_B]+[q_B^2]/8 .
$$

Write $d_1$ for the largest eigenvalue of $L$, $s=e-d_1$. The skew matrix $A$ has rank at most eight and $AA^*\le I-L$. Taking the sum of the largest eight eigenvalues gives $q_A\le4-s/2$. Furthermore $p\le d_1s+s^2/2\le s$. Consequently
$$
T\le14-7p/e+\big(7-7s/8+p/8\big)p\le14 .
$$
This excludes the proposed violation, including when $p=0$.

### Induction at a prescribed vertex

Now suppose the vertex bound fails. Use its cut with $e<11/10$, again taking $e>0$. In the splitting at the designated unit vector $x$ write
$$
L=\begin{pmatrix}r&v^*\\ v&L_0\end{pmatrix},\quad
p_0=\operatorname{tr}(\Lambda^2 L_0),\quad
a=(1-r)p_0,\quad b=p-p_0=r(e-r)-\|v\|^2 .
$$
Both $a,b$ are nonnegative and $b\le er$. Subscripts zero on forms denote restriction to the other eight coordinates. Skew completeness gives
$$
[\|B_0\|^2]=p_0,\quad [\|a_x B\|^2]=b,\quad
\|B_0\|^2\le p_0\le 7e^2/16 .
$$
The last bound uses eight eigenvalues of sum at most $e$.

The pure positive contribution satisfies
$$
W_+\le 7(1-r)-3a/e .
$$
This is immediate if $r=1$. Otherwise normalize $U_+ x$ and project the other positive columns off it, which leaves all the wedges containing that column unchanged. Their new Gram matrix is $I-L'$ with
$$
L'=L_0+vv^*/(1-r),\qquad
l=\operatorname{tr} L'\le e .
$$
Indeed $L^2\le L$ gives $\|v\|^2\le r(1-r)$. Diagonalize $L'$ on the other eight labels, normalize the images and complete any missing columns arbitrarily. These operations express $W_+/(1-r)$ as the sum of the incident triple scores in an orthonormal frame with each score multiplied by the product of $1-\eta_i$ on the triple, where $\eta_i$ are the eigenvalues of $L'$. The unweighted sum $w$ is at most seven by induction. If $l=0$ then $p_0=0$ and the assertion follows.

Let $U_i,V_{ij}$ be the single and double incidences of these triples. Deleting two of the eight leaves at most four by the seven-label vertex inequality in Section 6. Multiplying $U_i+U_j\ge w-4+V_{ij}$ by $\eta_i\eta_j$ and summing gives
$$
l\sum_i\eta_i U_i\ge (w-4)\operatorname{tr}(\Lambda^2 L')
+\sum_{i<j}\eta_i\eta_j V_{ij}+\sum_i\eta_i^2 U_i .
$$
The last sum dominates the preceding sum by the three-variable sum of squares on each triple. Since $l<2$, the second inclusion-exclusion bound gives loss at least $(w-4)\operatorname{tr}(\Lambda^2 L')/l$. The resulting upper bound increases with $w$ since $\operatorname{tr}(\Lambda^2 L')\le l^2/2$. Use $w\le7$, $L'\ge L_0$ and $l\le e$ to obtain the asserted estimate.

Put $u=a_x A$ and $z=a_x B$. Then $\|u\|^2\le1-r$ and
$$
a_x(A\wedge B)=u\wedge B_0+z\wedge A_0 .
$$
In the second term one may project $A_0$ off $z$ when $z\ne0$. This leaves at most three blocks with singular values at most one. By the triangle inequality in the bracket norm the mixed term is at most $(\sqrt a+\sqrt{3b})^2$. Likewise
$$
\|a_x\phi(A)\|^2\le3(1-r),\qquad
\|a_x\phi(B)\|^2\le\|z\|^2\|B_0\|^2 .
$$
The negative-half square in (Z) is at most $p_0 b/3$. The absolute cross contribution of the two pure sectors is at most $2\sqrt{ab/3}$ by applying Cauchy-Schwarz to $[\|z\|\|B_0\|]$. Combining yields
$$
W_x-7\le -(3/e-1)a-(7/e-3-7e^2/48)b+
(8/\sqrt3)\sqrt{ab}.
$$
Both loss coefficients decrease with $e$. At $11/10$ they are positive and their product exceeds $16/3$. The quadratic form is therefore nonpositive. This proves the vertex bound and completes both inductions.

### Direct consequences for the moment

For arbitrary positive ordered amplitudes the total and vertex terms of (K) are now nonpositive on both registers. Thus the conclusion of Section 18 for one exceptional leading amplitude holds on arbitrary registers, including a completely flat spectrum. Likewise it suffices that all but at most one active vector on each side be stabilizer vectors. Indeed every active pair then has a stabilizer leg, and the fixed-leg argument of Section 18 works in every dimension. The reserve proves exactly the orbit assertion of Section 16 for these spectra or restricted frames. These are statements about the moment. No classification of equality in the two unweighted incidence bounds is necessary.

## 29. A wider uniform interval and a test for each spectrum

Use Section 15 notation. The ordered value and the orbit description of Section 16 hold in arbitrary registers whenever
$$
\tau\le201/400 .
$$
There is also a scale-invariant sufficient condition for larger $\tau$. Divide the squared amplitudes by $\ell$, so $p_7=1$, $M=\sqrt{p_0\cdots p_7}$ in the new units and $d_i=p_i-1$ for $i<8$. Put $\gamma=(\tau-1/2)_+$. It suffices that
$$
\gamma (d_0d_1+d_0d_2+d_1d_2)\le(1-\tau)(1+4M/7).
$$

**Proof.** It remains to consider $\tau>1/2$. Use $b,B_{ij},E_{ij},c_{ij}$ from Section 26, with $d_7=0$. By Section 28,
$$
X_\tau-14\le-(1-\tau)b,\qquad W_i(\tau)\le7 .
$$
Consequently by (H) and Section 16 the excess divided by 96 is at most
$$
-(M+7/4)(1-\tau)b+(7/4)\sum_{i<j<7}c_{ij}E_{ij}
-J(C,C)/1152 . \tag{AA}
$$
Here $E_{ij}\le\gamma B_{ij}$, and each set in $b$ contributes on at most the three pairs among its other labels. The three largest possible products on such a triple have sum bounded by $d_0d_1+d_0d_2+d_1d_2$. This proves the spectrum test.

For the uniform bound take $\gamma\le1/400$ and put
$$
R=(p_0p_1+p_0p_2+p_1p_2)/M .
$$
We will bound the sum of pair terms in (AA) by $110\gamma M b$ plus charges paid by $J(C,C)$. If $R\le110$ no charges are needed. Otherwise put $\kappa=1-90/R$. Leave the fraction $1-\kappa$ of every pair with the direct estimate, at a cost of at most $90\gamma M b$. On the remaining fraction make the following allocations. All three group estimates in Section 26 still apply. Their only smallness requirement on $\gamma$ is $4\gamma\le1/L$ with $L\le20$.

### Separated first value

Suppose $p_0\ge2p_1$. We have $p_0>R$. Indeed $R\le3\sqrt{p_0p_1}$ first gives $p_0>50$. Also
$$
R\le \sqrt{p_0p_1}\left(y^{-1}+y/p_1+y/p_0\right),\qquad y=\sqrt{p_2}.
$$
The right side is convex for $1\le y\le\sqrt{p_1}$. Its endpoint bounds are $p_0/\sqrt2+\sqrt{p_0}+1$ and $3\sqrt{p_0}$, both less than $p_0$ in this range.

Use the first group estimate on pairs at zero, at cost at most $288\kappa\gamma p_0^2 J_1$ because there are at most six such pairs with $c_{0j}\le p_0p_1$. We allow transfers before applying this estimate. If $p_1p_2\le16M$, the unallocated pairs on any triple cost at most $18M$ in coefficient before multiplication by $\kappa$. This uses $p_1p_3\le M$.

If $p_1p_2>16M$, then $p_2>256p_3$ by squaring. As in Case 2 of Section 26, transfer weight $c_{12}$ from $02$ to pair with $12$ and, when $p_1<2p_2$, take the same weight also from $01$. Apply the second group estimate when $p_1\ge2p_2$ and the third otherwise. The respective costs are at most $72\gamma p_1^2J_2$ and $384\gamma p_2^2J_3$. Each remaining unallocated pair has coefficient at most $M$.

### Comparable first two values

Suppose $p_0<2p_1$. Every pair outside the first three labels, meaning a pair with at least one endpoint of index at least three, has coefficient at most $2M$ since $p_0p_3/M\le\sqrt{p_0/p_1}$. Thus their unallocated cost per triple is at most $6M$ before the factor $\kappa$.

If $p_1\ge2p_2$, use the second estimate for $01$ and for the pair of weights on $02,12$, omitting the latter if $d_2=0$. The ratio check is exactly Case 3 of Section 26. Since $p_0p_1\le2p_1^2$ and $p_0p_2\le p_1^2$, the cost is at most $216\kappa\gamma p_1^2J_2$. In this case $p_1>2R/3$. To check this, $R\le3\sqrt2 p_1$ first gives $p_1>25$. Use the same convex function of $y$ as above. At one the bound is $\sqrt2 p_1+\sqrt2+1$, and at $\sqrt{p_1}$ it is at most $(2\sqrt2+1)\sqrt{p_1}$. The latter is less than $3p_1/2$. The former is less than $R$ if $p_1\le2R/3$ and $R>110$.

Finally if $p_1<2p_2$, the three terms defining $R$ are at most $\sqrt8,\sqrt2,1$ times $\sqrt{p_2/p_3}$, respectively. Hence $R<(11/2)\sqrt{p_2/p_3}$, giving $p_2>400p_3$. As in Case 4 of Section 26, use the third estimate on the three pairs at cost at most $1536\gamma p_2^2J_3$.

### Payment from the spectral gaps

In total the terms kept with the direct estimate cost at most $(90+18)\gamma Mb$ when $R>110$. Every charged rank $j$ occurs only once and $p_{j-1}-p_j\ge p_{j-1}/2$. For a cost $K\gamma p_{j-1}^2 J_j$ it suffices that
$$
84K\le p_{j-1}^2 ,
$$
since $(7/4)\cdot16\cdot1200/400=84$. For $K=288\kappa,216\kappa$ use $p_0>R,p_1>2R/3$ in the respective cases and
$$
\kappa/R^2\le 4/(27\cdot90^2),
$$
by differentiation. For $K=72,384$ use the bound $256$ on the relevant value from below, and for $1536$ use $400$. Thus the total charge after multiplication by $7/4$ is at most $J(C,C)/1200$ by Section 5. Since $(7/4)110/400<1-201/400$, (AA) leaves a strictly positive coefficient of commutation loss. Apply Section 16 to finish, including all ties.

The general comparison for larger ratios is still open in this account. The total and the vertex inequalities are no longer conditional. A proof that every unweighted pair mass on nine vectors is at most three would suffice by (K). That pair inequality is not needed for the stated uniform result.

## 30. Pair incidences inside and outside a code

Let $x,y$ be orthonormal and let $Y$ be an orthogonal $k$-space with orthonormal basis $z_1,\ldots,z_k$. Write
$$
V(x,y;Y)=\sum_{i<j}\|F^*(x\wedge y\wedge z_i\wedge z_j)\|^2.
$$
This is a trace on the second exterior power of $Y$, so it is basis independent. For $0\le k\le7$ the inequality
$$
V(x,y;Y)\le\lfloor k/2\rfloor
$$
holds if either the specified pair lies in an eight-dimensional stabilizer code or $Y$ lies in such a code. No condition on the other subspace is imposed. For $k=7$ there are two further sufficient conditions on $Y$ alone. It may contain six vectors of a single stabilizer basis, or five vectors of such a basis whose labels contain no affine plane.

### A cut preserving the two specified vectors

In dimension eight the six-dimensional complement to a pair carries edge weights of degree exactly one by triple completion. For $k=6$ the sum is three. Deleting one vertex leaves two. For $k=3$ use the five-label bound. Even sizes follow by counting degrees, and $k=0,1$ give zero. This proves all feasible base cases.

Choose a Pauli half containing the code. The cut formula (Z) holds also with $C=a_y a_x$ in frame coordinates, where we denote the designated coordinate vectors by the same names as their images. Indeed the contraction just selects four-sets through the pair in the pulled-back forms. The argument holds with any number of columns up to nine.

Suppose first that the pair lies in the code. Diagonalize the positive-half Gram matrix on $Y$, with eigenvalues $\lambda_i$. The positive projections of these basis vectors are orthogonal to the pair and mutually orthogonal. In the positive pure contribution the four-set through $i,j$ therefore has its normalized score multiplied by $\lambda_i\lambda_j$. Zero projections contribute nothing. In the negative pure contribution every term vanishes. For the mixed part, $B$ vanishes on the two specified legs and the contracted mixed form is $A_{xy} B|_Y$. Thus the corresponding weights are $(1-\lambda_i)(1-\lambda_j)$ times squared matrix entries of skew Pauli compressions on normalized negative projections, averaged with weights $|A_{xy}|^2$ in the bracket. These averaging weights have bracket one by completeness.

For $0<t<1$ put $k_t=\#\{i:\lambda_i>t\}$. Replace each positive product by the smaller of its factors and do the same for the negative products. These minima are integrals of the two membership indicators for the same threshold, respectively both above $t$ or both below $t$. On the positive side induction applies in the smaller register because the image of the code is still an eight-dimensional stabilizer code. On the negative side the squared exterior norm of a skew contraction on $j$ coordinates is at most $\lfloor j/2\rfloor$ by the block form. Only nonzero projections are needed in either frame. Consequently
$$
V(x,y;Y)\le\int_0^1\big(\lfloor k_t/2\rfloor+
\lfloor(k-k_t)/2\rfloor\big)\,dt\le\lfloor k/2\rfloor .
$$

### A cut preserving the other space

Suppose instead that $Y$ lies in the code. Let $R$ be the two-by-two positive-half Gram matrix on the pair. The positive contribution is at most $\det R\lfloor k/2\rfloor$ by induction, normalizing the pair wedge if it is nonzero. The negative pure contribution vanishes. In the mixed part the contracted form is $B_{xy}A|_Y$. Since $[|B_{xy}|^2]=\det(I-R)$, it contributes at most $\det(I-R)\lfloor k/2\rfloor$. The two determinants sum to at most one by the eigenvalues of $R$. This proves the other assertion. In both inductions the cut can be repeated by choosing successive fixed bits of the code.

### Six coordinates or five without a plane

Use a Clifford to put the specified basis in standard coordinates. Let $C$ be the given set of six or five labels. Put $\alpha=x\wedge y$ and write $m_C(h)$ for the number of unordered pairs in $C$ of binary difference $h\ne0$. The contribution with two coordinates in $C$ is
$$
\sum_{a<b}|\alpha_{ab}|^2m_C(a+b) .
$$
Indeed the coordinates $a,b$ are outside $C$, and two parallel planes sharing a point must coincide. For a further unit vector $z$ in $Y$ orthogonal to the chosen coordinates, the contribution pairing $z$ with all coordinates in $C$ equals
$$
\sum_{a<b<c,\ a+b+c\in C}|(\alpha\wedge z)_{abc}|^2 .
$$
Here too each direction through the fixed coordinate gives one plane.

For six labels there is only one remaining vector $z$. If $m_C(h)=3$, translation by $h$ preserves $C$ and also its complement. Every such edge component of $\alpha$ therefore vanishes after wedging with $z$ and projecting onto triples whose sum belongs to $C$. Wedge multiplication by $z$ and the projection are contractions. The second sum is thus at most the total squared mass of the other edge components, on which $m_C\le2$. This gives three in all.

For five labels with no plane, $m_C(h)\le1$ for every nonzero $h$. Denote the two remaining vectors by $z,w$. The terms using $z$ with a coordinate or with $w$ sum to at most one by triple completion at $x,y,z$. The terms using $w$ with a coordinate sum to at most one by the same argument at $x,y,w$. This proves the asserted bound.

### Application to rank nine

On each register apply any of these tests separately to every active pair, also allowing the single stabilizer leg test of Section 18. Since reducing the last weight cannot increase an incidence, Sections 16 and 28 give the ordered comparison with its equality orbit. In particular it suffices on each side that the active vectors lie in a common eight-dimensional stabilizer code. It also suffices that six of the nine columns are members of a single stabilizer basis, or five are members whose labels contain no plane. In the latter two cases an active pair either uses one of these columns or leaves them in the other seven. The criteria are sufficient conditions on competitors and allow different codes on the two registers.

## 31. A pair on opposite sides of a Pauli cut

**Theorem.** Suppose that a two-dimensional subspace is invariant under a Hermitian Pauli and that the Pauli has both signs on it. Take any orthonormal basis $x,y$ of this subspace. For every orthogonal $k$-space $Y$,
$$
V(x,y;Y)\le\lfloor k/2\rfloor .
$$
There is no restriction on how $Y$ meets the two halves. In particular the mass on a specified pair in a nine-frame is at most three whenever the hypothesis on its span holds. Section 30 concerned a cut keeping the pair together. The mixed term here requires a different argument.

### An odd-dimensional estimate

Let $k$ be odd. Use brackets for integration against a finite positive measure. Let $s,t$ be complex vector functions with $k$ coordinates, each of norm at most one pointwise and with
$$
[|s_i|^2]\le1,\qquad [|t_i|^2]\le1 .
$$
For any diagonal $0\le L\le I$ we claim
$$
\left[\left\|L^{1/2}s\wedge(I-L)^{1/2}t\right\|^2\right]\le(k-1)/2 . \tag{AB}
$$
The measure need not be a probability measure. Only the individual second moments are used.

Write $\lambda_i=L_{ii}$, $a_i=2\lambda_i-1$ and $b_i=2\sqrt{\lambda_i(1-\lambda_i)}$, so $a_i^2+b_i^2=1$. The nonnegative matrix $N_{ij}=[|s_i|^2|t_j|^2]$ has every row and column sum at most one. Enlarge it entrywise to a doubly stochastic matrix $M$ by adding the outer product of the row and column deficits divided by their common total, if positive. In the Hilbert space of square integrable functions set $g_i=\bar s_i t_i$. Enlarge that space by mutually orthogonal new directions, one for each $i$, and extend $g_i$ by a component of length $\sqrt{M_{ii}-N_{ii}}$ on its own direction to obtain $h_i$. Thus $\|h_i\|^2=M_{ii}$.

By the Gram determinant the left side of (AB) is
$$
\sum_{i,j}\lambda_i(1-\lambda_j)N_{ij}
-\tfrac14\left\|\sum_i b_i g_i\right\|^2 .
$$
Replacing $N,g$ together by $M,h$ preserves the diagonal cancellation and only increases the other terms. After multiplication by four the resulting upper bound is
$$
k-\sum_{i,j}M_{ij}a_i a_j-\left\|\sum_i b_i h_i\right\|^2 .
$$

Put $S=\sum_i b_i^2$, $d=\sum_i M_{ii}$. The quantity to bound from below by two is
$$
\begin{aligned}
E&=k+\sum_{i,j}M_{ij}a_i a_j+\left\|\sum_i b_i h_i\right\|^2\\
 &= S+2d-2\sum_i b_i^2 M_{ii}
 +\tfrac12\sum_{i\ne j}M_{ij}(a_i+a_j)^2+\left\|\sum_i b_i h_i\right\|^2 .
\end{aligned}
$$
The second identity uses both marginals. If $S\ge2$, retain the diagonal contribution as $2\sum_i a_i^2M_{ii}$ and we are done.

Take $S<2$. By the Birkhoff decomposition, $M$ is the expectation of a permutation matrix. The probability that the permutation has no fixed points is at least $1-d$, by counting the expected number of fixed points. For any such permutation $\pi$ choose independent signs with expectations $a_i$. At least one sign agrees with its successor around the cycles since $k$ is odd. Taking expectations gives $k+\sum_i a_i a_{\pi(i)}\ge2$ since every successor is distinct from its source. In particular
$$
\tfrac12\sum_i(a_i+a_{\pi(i)})^2\ge2-S .
$$
On permutations with fixed points use only nonnegativity of the off-diagonal squares. Averaging, their contribution in $E$ is at least $(1-d)(2-S)$, also valid for $d>1$. It follows that
$$
\begin{aligned}
E-2&\ge Sd-2\sum_i b_i^2 M_{ii}+\left\|\sum_i b_i h_i\right\|^2\\
&\ge\sum_{i<j}\left(b_i\sqrt{M_{jj}}-b_j\sqrt{M_{ii}}\right)^2\ge0 .
\end{aligned}
$$
The second line uses the lower bound on the real part of each inner product from Cauchy-Schwarz. This proves (AB), including zero coordinates and incomplete marginals.

### Application of the estimate

The even case follows by counting degrees. In the odd case change basis on the pair to take $x$ in the positive half and $y$ in the negative half. This changes the pair wedge only by a phase. Use a Clifford to make the cut a coordinate sign and diagonalize the positive Gram matrix $L$ of the remaining columns. Write their projections as $\sqrt{\lambda_i}p_i$ and $\sqrt{1-\lambda_i}q_i$, respectively. The nonzero normalized vectors on each side are orthonormal and orthogonal to the designated vector on that side. Set unused vectors to zero.

Apply (Z) with contraction through both designated legs. Both pure terms vanish. In the mixed term the only contributing entries join $x$ to the positive projections and $y$ to the negative projections. Up to one common sign the contracted two-form is precisely the wedge in (AB), with
$$
s_i=x^*W\bar p_i,\qquad t_i=y^*W\bar q_i
$$
in half-space coordinates and $W$ ranging over skew Paulis in that register. The norm bounds follow by orthogonality and unitarity. Skew completeness gives the second moments, one for a nonzero normalized vector and zero otherwise. This proves the theorem. The same derivation of (Z) works for any number of columns by pullback of four-forms.

For rank nine this condition can be combined pair by pair with all the tests in Section 30 on either register. For example, take the active columns in distinct joint eigenspaces of one commuting family of Paulis, one column per occupied eigenspace. Any two of them have opposite signs on some generator, even if the states inside the eigenspaces are arbitrary. Sections 16 and 28 then give the ordered bound and equality criterion if the other register also passes the pair tests. No Pauli separating a general two-dimensional subspace is assumed to exist.

### A cut preserving the seven remaining vectors as a space

Here the specified pair is arbitrary. Suppose instead that $Y$ is invariant under a Pauli and its dimensions on the two sides are $3,4$ or $1,6$ in either order. Then $V(x,y;Y)\le3$. The two dimensions $2,5$ also suffice if the five-space in its own half admits a further nontrivial Pauli splitting there. No individual vector of a chosen basis needs to be an eigenvector.

We prove a recursion for a $k$-space with a Pauli splitting of dimensions $r,s$, $r+s=k$. Suppose the bound by the integer part of half the dimension is available for the two subspaces in the smaller register against arbitrary orthogonal pairs. Then the bound holds for $Y$ in the original register. In fact only the odd-dimensional parts need a hypothesis, by degree counting.

Choose an adapted basis of $Y$. By diagonalizing the positive Gram matrix on the pair, write
$$
x=\sqrt a\,p_1+\sqrt{1-a}\,q_1,\qquad
y=\sqrt b\,p_2+\sqrt{1-b}\,q_2 ,
$$
where the nonzero normalized projections $p_i$ in the first half and $q_i$ in the second are orthonormal on each side and orthogonal to the corresponding part of $Y$. Zero projections can be left out.

For an edge of $Y$ in the first half, the term in (Z) with multiplier $1/3$ uses just the two $p$ projections, and the other term uses just the two $q$ projections on the pair. The former sums to at most $ab\lfloor r/2\rfloor$ by hypothesis. The latter sums to at most $(1-a)(1-b)\lfloor r/2\rfloor$ by the skew block bound in the first half and $[|q_1^*W\bar q_2|^2]=1$ when both factors are present. The same estimate holds with $s$ for an edge inside the second half.

For a crossing edge only the second term of (Z) contributes. Let $U,V$ be the frames of the two parts of $Y$ in half-space coordinates. Let $P,Q$ have columns $U^*W\bar p_i$ and $V^*W\bar q_i$, using zero for missing columns. These matrices are contractions. The matrix of crossing coefficients is, up to sign,
$$
P\begin{pmatrix}0&\sqrt{a(1-b)}\\-\sqrt{b(1-a)}&0\end{pmatrix} Q^{\mathsf T}.
$$
Dropping $Q^{\mathsf T}$ increases the Frobenius norm weakly. The bracket of the squared norm of either column of $P$ is at most $r$ by skew completeness. Dropping $P$ instead gives the corresponding bound with $s$. The crossing contribution is thus at most
$$
(a(1-b)+b(1-a))\min(r,s).
$$
The two coefficients $ab+(1-a)(1-b)$ and $a(1-b)+b(1-a)$ sum to one. Both $\lfloor r/2\rfloor+\lfloor s/2\rfloor$ and $\min(r,s)$ are at most $\lfloor k/2\rfloor$, proving the recursion. The base case at dimension three follows from the five-label inequality of Section 3. A nontrivial split of a five-space leaves only even dimensions and odd dimensions at most three. This proves all the stated cases. In particular a counterexample with an invariant seven-space split as two and five would require a counterexample on the five-dimensional side.

### Two tests without an invariant subspace

There are also tests using only transition probabilities or ordinary Pauli traces. We give the reduction for arbitrary odd $k$. Write $P$ for the projection onto the designated pair, $Q$ for the projection onto $Y$, and $P_0=I-P-Q$. All Paulis now act on the full register. For each label $a$ put
$$
f_a=\operatorname{tr}(P W_a),\quad g_a=\operatorname{tr}(Q W_a),\quad
v_a=\operatorname{tr}(P W_a Q W_a),\quad
d_a(B)=\operatorname{tr}(B W_a B W_a).
$$
Define
$$
\begin{aligned}
B_*&=D^{-1}\sum_a f_a^2g_a^2,\\
C_*&=D^{-1}\sum_a g_a^2d_a(P)=D^{-1}\sum_a f_a^2d_a(Q),\\
L_*&=D^{-1}\sum_a f_ag_av_a .
\end{aligned}
$$
The two expressions for $C_*$ agree because $d_a(P)=D^{-1}\sum_b\chi_a(b) f_b^2$, and similarly for $Q$. Here $L_*$ is local to this calculation.

The pair bound follows from either of the following sufficient conditions:
$$
B_*\le4(k-1)/3,\qquad C_*-L_*\le 2(k-1).
$$
For example, when $k=7$ it suffices that $D\ge256$ and $|f_a|\le1$ at every nonidentity label, with no assumption on the other seven vectors. Indeed Parseval then gives $B_*\le196/D+7-49/D\le8$.

To prove the tests let $\alpha=x\wedge y$, let $K=\Lambda^2 Q$, and let $P_\alpha$ be the projection on $\alpha$. For skew labels define $p_s=m(P_\alpha)_{ss}$, $q_s=m K_{ss}$ in the basis $E_s$ of Section 2. Thus $p_s$ is the squared pair coefficient and $q_s$ the sum over edges of $Y$. Put $T_*=[p_s q_s]$. The mixed coefficient in (A), or the preceding projector computation, gives
$$
V=T_*-\sum_{i,j}\chi_i(j)(P_\alpha)_{ij}K_{ij}.
$$
Here $i,j$ run over skew labels. In fact the mixed term in the squared norm on the left of (A) recovers the same character sum since the two projections have orthogonal ranges.

Let $U_\pm$ be $1/m$ times the sum of
$\|K(\Lambda^2 W_s)\bar\alpha\|^2$ over the symmetric and skew sectors respectively. In the $E_i$ coordinates conjugation of $\alpha$ conjugates its entries and reverses the common sign. Use $\Lambda^2 W_s E_i=\epsilon_s\chi_s(i)E_i$. The character sum over labels with $\epsilon_s=\pm1$, divided by $m$, equals $D\delta_{ij}\pm\chi_i(j)$ on $i+j$ because $\epsilon_{i+j}=\chi_i(j)$ for skew $i,j$. It follows that
$$
U_-=T_*+V,\qquad U_+=3T_*-V .
$$

For any projection $B$ write $z_s(B)=\operatorname{tr}(B W_s\bar B W_s)$. On skew labels the two choices $B=P,Q$ give $2p_s,2q_s$. The signed transform of Section 2 gives
$$
4T_*=D^{-1}\sum_s(1-\epsilon_s)z_s(P)z_s(Q)=B_*-C_* .
$$
Indeed the unsigned product sum follows by orthogonality. The signed part is $D^{-2}\sum_{a,b}\chi_a(b)f_a^2g_b^2$. Since $C_*\ge B_*/2$ by Cauchy-Schwarz on the pair, nonnegativity of $U_+$ gives $V\le3B_*/8$.

For the second test let $\lambda_s,\mu_s$ be the two eigenvalues of $P W_s\bar Q W_s P$ on the pair. Their product is the summand defining $U_-$ on skew labels, by the two-dimensional Gram determinant. Their sum is $D^{-1}\sum_a\epsilon_a\chi_s(a) f_a g_a$. The same transform yields
$$
[(\lambda_s+\mu_s)^2]=B_*-L_*,
\qquad 4V=C_*-L_*-[(\lambda_s-\mu_s)^2].
$$
This proves the second implication. In particular the exact remaining inequality for the general pair is
$$
2k-C_*+L_*+[(\lambda_s-\mu_s)^2]\ \ge\ 2.
$$
The first three terms together are nonnegative. In fact they equal
$$
\frac1{2D}\sum_a\left(
g_a^2\operatorname{tr}(P W_a P_0 W_a)
+f_a^2\operatorname{tr}(Q W_a P_0 W_a)
+(f_a+g_a)^2 v_a\right)
$$
by Parseval and $P+Q+P_0=I$. Nonnegativity alone yields only the even-size estimate $V\le k/2$. Thus a violation at size seven requires simultaneous concentration $B_*>8$ and a sum of the displayed nonnegative costs, including the squared eigenvalue difference, strictly less than two.

## 32. A uniform last ratio through 101/200

**Theorem.** Use the ratio of squared amplitudes in Section 15. For arbitrary qubit registers, the ordered rank-nine value and the equality orbit of Section 16 hold whenever
$$
\tau\le101/200 .
$$
We retain the normalization of Section 29, in particular $p_7=1$. We can take $0<\gamma=\tau-1/2\le1/200$ by Section 20. The total and vertex estimates in Section 28 give (AA). We refine the group constants and distinguish the sizes of the gaps used to pay for each group.

### Group constants

Keep $A_{ij},B_{ij},E_{ij},J_r$ from Section 26. Its triangle inequality at a specified leg $x$, with approximation $v$ on a stabilizer line, gives
$$
\sqrt{B_{ij}(x)}\le\sqrt{2A_{ij}(x)}+(\sqrt6+1)\|x-v\| .
$$
Squaring with multipliers $5$ and $5/4$ gives $B_{ij}(x)\le10 A_{ij}(x)+15\|x-v\|^2$. This suffices even for the largest permitted weight ratio twenty since $10\gamma\le1/20$. Thus Section 26 gives the following upper bounds, with the common factor $\gamma$ omitted.

1. For one pair at zero the bound is $60J_1$.
2. For pair $01$ it is $45J_2$. For pairs $0j,1j$ of positive weights with ratio at most five in either direction it is $45wJ_2$, where $w$ is the larger weight.
3. For the three internal pairs in the first three labels with positive weights of ratio at most twenty it is $120wJ_3$, with $w$ the largest weight.

Indeed multiply the alignment errors $4J_1,3J_2,8J_3$ there by fifteen. In the large-defect alternative for rank two, $J_2\ge2/25$ and $B_{ij}\le1$ give the two bounds directly. As before, change basis only after taking the unweighted sum, and average the two choices of leg on each of the three internal pairs in part 3.

### Allocation

Use $R=(p_0p_1+p_0p_2+p_1p_2)/M$. If $R\le56$, the direct estimate $E_{ij}\le\gamma B_{ij}$ costs at most $56\gamma Mb$ in the sum of pair terms before the factor $7/4$ in (AA). Otherwise set
$$
\kappa=1-46/R.
$$
Use the direct estimate on the fraction $1-\kappa$, costing at most $46\gamma Mb$. For the remaining fraction we list costs with $\kappa\gamma$ suppressed. Any unallocated terms use the direct estimate, with coefficient sum at most $10M$ on each triple as verified below. The coefficients $c_{ij}$ lie between $(5/7)d_i d_j$ and $d_i d_j$.

**Separated top.** Suppose $p_0\ge2p_1$. If $p_0\ge4p_1$, use part 1 on all pairs at zero. This costs at most $90p_0^2J_1$, since $6\cdot60p_0p_1\le90p_0^2$. For $2p_1\le p_0<4p_1$ use it only on $01,02$, costing at most $60p_0^2J_1$. These costs apply also to the smaller residual weights after a transfer.

If $p_1p_2>8M$, then $p_2>64p_3$. Make the transfer of Section 26 from $02$ to form a group with $12$ at common weight $c_{12}$. If $p_1\ge2p_2$, part 2 costs at most $45p_1^2 J_2$. Otherwise take the same weight from $01$ too, and use part 3 at cost at most $240p_2^2J_3$ since $p_1<2p_2$. The subtractions are valid since $d_0\ge2d_1\ge2d_2$. If $p_1p_2\le8M$ omit the transfer.

Among unallocated pairs away from zero, only $12$ can cost more than $M$, since $p_1p_3\le M$. Its remaining coefficient is at most $8M$. At zero any unallocated pair has other index at least three and coefficient at most $2M$, by $p_0p_3/M\le\sqrt{p_0/p_1}$ in the case $p_0<4p_1$. On a triple containing $12$ the other two pairs are either allocated at zero or each bounded by $M$. Without $12$ the cost is at most $6M$.

**Comparable top.** Suppose $p_0<2p_1$. Outside the first three labels all pairs with at least one such endpoint cost at most $2M$ each by the same inequality for $p_0p_3$. If $p_1\ge2p_2$, use part 2 on $01$ and on the group $02,12$, omitting the group if $d_2=0$. For positive weights $d_0/d_1\le3$ gives a ratio at most $21/5$. The cost is at most $135p_1^2J_2$ since $p_0p_1\le2p_1^2$ and $p_0p_2\le p_1^2$. If $p_1<2p_2$, then $R<(11/2)\sqrt{p_2/p_3}$ by Section 29, giving $p_2>100p_3$. The ratios of the three weights are below twenty by $d_0/d_2<5$ and the bounds on $c_{ij}$. Part 3 costs at most $960p_2^2J_3$.

### Gap comparisons

A charge $K\kappa\gamma p^2 J_j$ at $p=p_{j-1}$ costs at most $(p-p_j)^4J_j/1200$ after multiplication by $7/4$ provided
$$
168K\kappa\left(\frac{p}{2(p-p_j)}\right)^4\le p^2 .
$$
For $R>56$ we have by differentiation
$$
\frac{\kappa}{R^2}\le\frac4{27\cdot46^2}=a,\qquad
\frac{\kappa}{R^4}\le\frac{256}{3125\cdot46^4}=b_* .
$$

For the separated top, $p_0>R$. Indeed $R\le3\sqrt{p_0p_1}$ first gives $p_0>26$, and the two endpoint bounds $p_0/\sqrt2+\sqrt{p_0}+1$ and $3\sqrt{p_0}$ in Section 29 are both smaller than $p_0$. Now $168\cdot60a<1$ and $168\cdot90(2/3)^4a<1$ suffice, using gap fraction at least $3/4$ for the second check. For transfers with $K=45$ use $p_1>128$ and $168\cdot45<128^2$. For $K=240$ use $p_2>64$ and $168\cdot240(32/63)^4<64^2$.

For the comparable top with $p_1\ge2p_2$, $p_1>2R/3$. Indeed $p_1>13$ by $R\le3\sqrt2p_1$. If $p_1\le2R/3$, the endpoint bounds of Section 29 are $\sqrt2p_1+\sqrt2+1<R$ since $R>56$, and $(2\sqrt2+1)\sqrt{p_1}<3p_1/2\le R$, a contradiction. If $p_2\le p_1/4$ use $168\cdot135(2/3)^4 a<4/9$. Otherwise
$$
R\le(\sqrt8+1+1/\sqrt2)\sqrt{p_1}<\sqrt{21p_1}
$$
by bounding the three products separately. Here $168\cdot135\cdot21^2 b_*<1$. In the remaining case $p_1<2p_2$, use $p_2>(2R/11)^2$ and gap fraction above $99/100$. The needed comparison is $168\cdot960(50/99)^4(11/2)^4 b_*<1$.

Each rank occurs only once in the totals. Thus by Section 5 the combined charge is at most $J(C,C)/1200$. Direct estimates cost at most $56\gamma Mb$ before multiplication by $7/4$. Since $(7/4)56/200=49/100<1-101/200$, (AA) retains the strictly positive loss coefficient $1/1152-1/1200$ on $J(C,C)$. This proves the assertion by Section 16, including tied amplitudes. The spectrum-dependent test in Section 29 and the individual pair tests in Sections 30 and 31 remain available outside this interval.

## 33. A bound from the kernels of skew compressions

Let $Y$ denote both an isometric frame with an odd number $k$ of columns $u_i$ and its range. Write $Q=YY^*$. Allow any unit two-form $\alpha$ on $Y^\perp$, including $x\wedge y$ for a specified orthonormal pair. Write $\alpha=b(A)$ for its skew matrix. For skew Pauli labels set
$$
t_s=-\tfrac12\operatorname{tr}(W_s\bar A),\qquad
n_s=\dim\ker(Y^*W_s\bar Y),\qquad
r=[|t_s|^2/n_s].
$$
Thus $t_s=x^*W_s\bar y$ for a pair. The compressed matrices are skew, so $n_s\ge1$. Define
$$
V=\sum_{i<j}\|F^*(\alpha\wedge u_i\wedge u_j)\|^2,\qquad c=k-2V .
$$

**Theorem.** In arbitrary registers,
$$
c\ge\frac1{3r-2/k}\ge\frac{k}{3k-2}.
$$
If $Y$ has a real frame in some Clifford coordinates, in those coordinates we have
$$
c\ge\frac1{2r-1/k}\ge\frac{k}{2k-1}.
$$
No reality hypothesis on $\alpha$ is needed. At $k=7$ the resulting unconditional bound on pair mass is $63/19$. With the reality assumption it is $42/13$. In particular the desired bound of three holds if
$$
[|t_s|^2\mathbf1_{\{n_s=1\}}]\le1/7 ,
$$
or through $5/14$ in the real case. Indeed $[|t_s|^2]=1$ by completeness, and the other nullities are at least three. Thus $r$ is at most one third plus two thirds of the displayed weight.

### An exact expression for the loss

Use the scaled inner product $\langle f,g\rangle=[\operatorname{tr}(f_s^*g_s)]$ on arrays of matrices. In label space put $T_{st}=\chi_s(t)/m$ and $L=I-T$. By Section 2, $L$ is three times an orthogonal projection. It commutes with all constant operations on the output rows. Set $w_s=t_s W_s\bar Y$. The skew Pauli expansion and commutation law give
$$
\bar A=-m^{-1}\sum_s t_sW_s,\qquad
(Lw)_s=(t_s W_s+W_s\bar A W_s)\bar Y.
$$
Pair column $i$ with $z$ on the left. The result is
$\langle\alpha\wedge z\wedge u_i,\phi(W_s)\rangle$.
Indeed on $\alpha=x\wedge y$ the first term pairs $x,y$ and the other two pair $x$ with $z$ or $u_i$ with opposite signs. Conjugate linearity gives the identity in general.

The triple completion identity applies to every three-form. In the coordinate basis a triple has a unique completing point and plane direction. Conversely the completing point and direction determine the triple. Hence the sum over the full orthonormal basis of completing vectors is the squared norm of the three-form. Apply this to $\alpha\wedge u_i$, of norm one. Summing over $i$ counts each internal edge twice. The complementary sum and the frame formula of Section 2 yield
$$
c=\tfrac13\|(I-Q)Lw\|^2 .
$$

### Testing the complementary sum

Let $R_s$ be the orthogonal projection on the kernel in the theorem divided by $n_s$. Write $h_s=w_s R_s$. Then $Qh_s=0$ and $\|h\|^2=r$. Also $Y^{\mathsf T}\bar A=0$ and $W_s^2=I$, so
$$
\langle h,Lw\rangle=[|t_s|^2\operatorname{tr}R_s]=1.
$$
Since $L^2=3L$, projecting $h$ onto the range of $L$ and using Cauchy-Schwarz gives
$$
1\le c\langle h,Lh\rangle=c(r-\langle h,Th\rangle).
$$
In particular $\langle h,Th\rangle\ge r-1$ is a further sufficient condition for $V\le(k-1)/2$.

To estimate the last quadratic form, introduce two tensors with ordinary unscaled Euclidean norms,
$$
M_{abjl}=m^{-1}\sum_s\bar t_s(W_s)_{ab}\overline{(R_s)_{jl}},
\qquad N_{aijl}=\sum_b M_{abjl}\bar Y_{bi}.
$$
Then
$$
\langle h,Th\rangle=\sum_{a,i,j,l} N_{aijl}\overline{N_{ajil}} .
$$
Indeed in the expansion of the inner product the factor
$\chi_s(t)(W_s\bar Y)_{\cdot j}^*(W_t\bar Y)_{\cdot i}$
equals $(W_t\bar Y)_{\cdot j}^*(W_s\bar Y)_{\cdot i}$ by commutation. The remaining factors are $\bar t_s t_t\overline{(R_s)_{jl}}(R_t)_{il}/m^2$.

Orthogonality gives $\|M\|^2=2r$ since $D=2m$. Summing on $j=l$ yields $A$ since $\bar W_s=-W_s$. The orthogonal component $A\otimes I_k/k$ therefore has squared norm $2/k$. This component vanishes on contraction with $\bar Y$, because $A\bar Y=0$. Contraction has norm at most one. Thus
$$
\langle h,Th\rangle\ge-\|N\|^2\ge-2(r-1/k).
$$
This proves the first estimate. For a real frame the kernel projections are real symmetric since the compressed matrices are purely imaginary. Hence $N$ is symmetric in $j,l$. The squared norm of the sum over the three cyclic permutations of $i,j,l$ is $3\|N\|^2+6\langle h,Th\rangle$. Nonnegativity gives the improved estimate. Clifford changes of coordinates preserve the exterior score by Section 2.

The two nonnegative terms in the reduction of Section 31 sum to $2c$ for a simple pair. The general lower bound here gives $14/19$ for their sum at size seven. It does not reach two without additional hypotheses.

## 34. A uniform last ratio through 51/100

**Theorem.** The value and equality orbit in Section 16 hold for arbitrary registers when the ratio of the last two squared amplitudes satisfies
$$
\tau\le 51/100.
$$
Use (AA) and the normalization of Section 29. It suffices to handle $0<\gamma=\tau-1/2\le1/100$.

### Sharper alignment costs

Use the three estimates of Section 32 with the following changes. For a single pair at zero take $33J_1$, for the internal pair or a group at rank two take $25wJ_2$, and for the internal triple take $40wJ_3$. As before the common factor $\gamma$ is suppressed and the maximum weight $w$ is one for an unweighted pair. We require ratios at most ten in all groups. Thus $10\gamma\le1/10$ permits the same unweighted sums and the same estimate $B\le10A+15\|x-v\|^2$.

At odd rank $j=1,3$ take the coordinate projection supplied by Section 23. Write $z$ for the sum of squared principal sines. Then $z\le4J_j$ and the squared off-diagonal norm is at most $4J_j$. In the chosen coordinates the diagonal deficits on the selected set and the diagonal entries outside it each sum to $z$. Squaring within these two sets bounds their combined sum of squares by $2z^2$. Consequently
$$
2z(1-z)\le4J_j .
$$
For $J_1\ge1/33$ use $B\le1$. Otherwise $z<4/33$ and the quadratic inequality implies $z<1/14$ since $13/196>2/33$. Projection on the approximating line costs $z\le(28/13)J_1$, with $15\cdot28/13<33$.

At rank three use the direct estimate when $J_3\ge3/40$. Otherwise $z<3/10$, and then $z<1/5$ by the quadratic inequality. The polar alignment of Section 26 costs at most
$$
2z/(1+\sqrt{1-z})\le 5J_3/(1+\sqrt{4/5}) .
$$
Multiplication by fifteen gives less than $40J_3$. At rank two use $B\le1$ on at most two pairs if $J_2\ge2/25$. Otherwise the two principal cosines have product $c_0>47/50$ by Section 26. Their sum is at least $2\sqrt{c_0}$, so polar alignment costs at most
$$
4(1-\sqrt{c_0})\le
\frac{5J_2}{2c_0(1+\sqrt{c_0})}<\frac53 J_2
$$
by $16c_0(1-c_0)/5\le2J_2$. This proves the stated costs.

### Fraction charged to the gaps

Use $R$ from Section 32. If $R\le28$ use the direct bound. Otherwise set
$$
\kappa=\frac{R-28}{R-8},\quad x=p_0/p_1,\quad y=p_1/p_2,\quad
L=(xy+x+1)/\sqrt x .
$$
Then $R\le L\sqrt{p_2/p_3}$ by the product in $M$. On fraction $1-\kappa$ use the direct bound. On fraction $\kappa$ allocate as follows. Costs below omit $\kappa\gamma$.

* For $x\ge2$ allocate $01,02$ at rank one if $x<4$, and all pairs at zero otherwise. The respective costs are at most $33x(1+1/y)p_1^2J_1$ and $198x p_1^2J_1$. As in Section 32 allow an initial transfer if $p_1p_2>6M$. Then $p_2>36xp_3\ge72p_3$. For $y\ge2$ match $12$ with the same weight from $02$, costing at most $25p_1^2J_2$. For $y<2$ match it with the same weight from both $01,02$, costing at most $80p_2^2J_3$. The weights suffice by the coefficient bounds of Section 32.
* For $x<2$ and $y\ge2$ allocate $01$ and the group $02,12$ at rank two, at cost at most $25x(1+1/y)p_1^2J_2$. Omit a zero group. Section 32 bounds the ratio by $21/5$.
* For $x,y<2$ allocate the three internal pairs at rank three. Here $L^2\le49/2$, so $p_2>32p_3$. Thus $d_0/d_2<5$ and the weight ratio is less than seven. The cost is at most $40xy^2p_2^2J_3$.

On each triple the unallocated coefficient sum is at most $8M$. In the first case an unallocated $12$ costs at most $6M$, and its two companions at most $M$ each unless already allocated. Otherwise every unallocated pair costs at most $2M$ as in Section 32. Hence direct costs before the factor $7/4$ total at most
$$
((1-\kappa)R+8\kappa)\gamma Mb=28\gamma Mb.
$$

### Verifying the gap costs

A cost $C J_j$ in this list is paid if $21\kappa C\le(p_{j-1}-p_j)^4$, since $1200(7/4)\gamma\le21$. For the transfers the two sufficient comparisons are
$$
21\cdot25\cdot16<144^2,\qquad
21\cdot80(72/71)^4<72^2 .
$$
For the other comparisons use
$$
\frac{\kappa}{R^2}\le a=\frac4{27\cdot28\cdot20},\qquad
\frac{\kappa}{R^4}\le b_0=\frac{256}{3125\cdot28^3\cdot20}.
$$
Indeed $\kappa\le(28/20)(1-28/R)$ and differentiation gives the bounds. Since $p_2\ge\max(1,R^2/L^2)$, we have
$$
\kappa/p_1^2\le\min(a L^2/y^2,b_0 L^4/y^2).
$$
For the rank-three group $x,y<2$ the required ratio is bounded by
$$
21\cdot320 b_0(49/2)^2(32/31)^4<1.
$$
For the remaining groups multiply the last minimum by the applicable factor
$$
\begin{aligned}
D_1&=21\cdot33x(1+1/y)/(x-1)^4 &&(2\le x<4),\\
D'_1&=21\cdot198x/(x-1)^4 &&(x\ge4),\\
D_2&=21\cdot25x(1+1/y)/(1-1/y)^4 &&(x<2,\ y\ge2).
\end{aligned}
$$
For either power of $L$ the first two products decrease in $x$ and the third increases. This follows from $0\le x\partial_x\log L\le1/2$. Set $x=2,4,2$ respectively. For $y\ge24$ use $a$ and take $y=24$, since $L/y$ and the factors are nonincreasing. Up to $24$ use $b_0$. For the first two products the maximum is at $1$ or $24$, since each is a positive sum of powers of $y$ and hence convex in $\log y$. For the third it is at $2$ or $24$. Indeed the variable part is $y(y+1)(2y+3)^4/(y-1)^4$, a positive sum of powers of $y-1$. Direct substitution gives the following strict upper bounds, in the displayed order of the factors:
$$
\begin{array}{c|ccc}
 & D_1 & D'_1 & D_2\\ \hline
 b_0\text{ at the lower endpoint}&0.081&0.016&0.706\\
 b_0\text{ at }24&0.792&0.433&0.711\\
 a\text{ at }24&0.863&0.241&0.775
\end{array}
$$
These finite comparisons are repeated with rational arithmetic in the accompanying checks.

There is at most one combined charge at each rank. Thus Section 5 pays the charges from $J(C,C)/1200$. The direct cost after multiplication by $7/4$ is at most $(49/100)Mb\le(1-\tau)Mb$. Even at the endpoint (AA) retains the strictly positive commutation coefficient $1/1152-1/1200$. Section 16 gives the stated orbit, including tied entries.

## 35. A matrix test and a marked column

Retain $Y,k,Q,A,t_s,w,L,T$ from Section 33. Put
$$
Z_s=Y^*W_s\bar Y,\quad P_s=\operatorname{proj}_{\ker Z_s},
\quad p_s=|t_s|^2,\quad G=[p_s P_s],\quad \mu=\operatorname{tr}G.
$$
Here $P_s$ is the full projection. Thus $0\le G\le I$, $\mu=[p_s n_s]\ge1$ and $[p_s]=1$.

### Keeping the entire matrix of averages

**Proposition.** In addition to the estimates of Section 33 one has
$$
c\ge\frac{\mu^2}{3\mu-2\operatorname{tr}(G^2)},\qquad
c\ge\frac{\mu^2}{2\mu-\operatorname{tr}(G^2)}
\quad\text{in real coordinates for }Y
$$
where the first estimate is unconditional. In particular at $k=7$ the pair bound $V\le3$ follows if the $p$-weight of nullity one is at most $1/3$, or at most $5/8$ for a real frame in Clifford coordinates.

**Proof.** In the tensor calculation of Section 33 take $R_s=P_s$, $h_s=w_sP_s$. Then $Qh=0$, $\langle h,Lw\rangle=\mu$ and $\|h\|^2=\mu$. Thus $\mu^2\le c\langle h,Lh\rangle$. The same exchange of indices gives $\langle h,Th\rangle$ as the contraction of $N$ with its transpose in $i,j$. Now $\|M\|^2=2\mu$. For every $j,l$ project the $a,b$ slice onto $A$ in the Frobenius metric. Since $\operatorname{tr}(A^*W_s)=2t_s$ and $\|A\|_F^2=2$, the component is precisely $A\,\overline{G_{jl}}$. It disappears upon contraction with $\bar Y$. Therefore
$$
\|N\|^2\le 2\mu-2\operatorname{tr}(G^2).
$$
The exchange costs at most this squared norm, and at most half of it for a real frame by the cyclic sum of Section 33. This proves both bounds. Their denominators are at least $\mu$. Since $\operatorname{tr}(G^2)\ge\mu^2/k$, the respective sufficient thresholds for $c\ge1$ are $\mu\ge3k/(k+2)$ and $\mu\ge2k/(k+1)$. If the nullity-one weight is $a$, then $\mu\ge3-2a$. Substitution gives the assertions. These are sufficient conditions. Even at $\mu=1$ one can use the actual matrix, for example when all kernels of positive weight coincide.

### A weighted bound without any condition on the kernels

**Theorem.** Choose a marked column, say $u_k$. Give mass one to pairs in the other $k-1$ columns, and mass $\tau$ to pairs using $u_k$. Write $V_\tau$ for the resulting sum of the edge scores defining $V$. For every odd $k$ and every unit two-form on $Y^\perp$,
$$
V_\tau\le(k-1)/2\qquad(0\le\tau\le5/9).
$$
At $k=7$ this applies to the seven remaining columns of a nine-frame for any specified pair disjoint from the marked column.

**Proof.** Let $B_i$ be the sum of the edge scores incident to column $i$ and $D_i=1-B_i$. Using the norm on arrays from Section 33 and its triple completion identity one column at a time gives
$$
B_i=\tfrac13\|QLw e_i\|^2,\qquad
D_i=\tfrac13\|(I-Q)Lw e_i\|^2 .
$$
Here $e_i$ is a column coordinate and $L$ acts only on the labels. The completion by $u_i$ itself is zero. Since $QL=LQ$ and $\|L\|\le3$,
$$
B_i\le3\|Qw e_i\|^2=3[p_s\|Z_s e_i\|^2]\le3(1-G_{ii}).
$$
Indeed $Z_s$ has norm at most one and kills the range of $P_s$.

For the complementary estimate put $U_s=W_s\bar Y$. This is an isometry and $Q U_s P_s=0$. Use $Y^{\mathsf T}\bar A=0$ in the formula for $Lw$ to obtain
$$
P_s U_s^*(I-Q)(Lw)_s=P_s U_s^*(Lw)_s=t_s P_s .
$$
Taking squared norms on each column yields $D_i\ge G_{ii}/3$. Hence, writing $B=B_k$,
$$
d=\sum_{i<k}D_i\ge(\mu-G_{kk})/3\ge(1-G_{kk})/3\ge B/9 .
$$
An edge not using the marked column was counted twice in $\sum_{i<k}B_i$, and a marked edge just once. Therefore
$$
2V_\tau=k-1-d+(2\tau-1)B .
$$
This proves the bound, even when $B=0$. This argument uses neither the exchange estimate nor reality.

**Corollary.** For arbitrary registers the ordered maximum and the equality orbit at rank nine hold through $\tau=5/9$. For larger ratios it suffices, on each side, that every active pair pass any of the unweighted tests or satisfy
$$
(2\tau-1)B\le(\mu-G_{77})/3
$$
in the local numbering $1,\ldots,7$ with the ninth vector marked. Indeed apply the theorem with $\alpha$ the wedge of each active pair. Total and vertex masses are bounded by Section 28, since the last weight is at most one. Apply Section 16 with the entire commutation reserve. This also gives a direct proof for $51/100$ independent of the allocation in Section 34.

## 36. An interval through 127/225

**Theorem.** In the notation of Section 15 the maximum and the orbit classification hold on arbitrary registers if
$$
225t^2\le127\nu_7^2 .
$$
No assumption on the seven larger amplitudes is required. With $p_7=1$ as in Section 29 the more general sufficient test there also holds with $\gamma=(\tau-5/9)_+$.

**Proof.** It remains to treat $0<\gamma=\tau-5/9\le2/225$. In (AA) keep the actual weighted excess $E_{ij}=V_{ij}(\tau)-3$. Set $A_{ij}=3-V_{ij}(5/9)$, so $E_{ij}=\gamma B_{ij}-A_{ij}$ and $A_{ij}\ge0$ by Section 35. This already proves the spectrum test by the triple count of Section 29 without any upper restriction on $\gamma$.

For the uniform interval, we check how the alignment costs of Section 34 change. With a specified leg $x$ varying, extend the constant term of $A_{ij}$ to $3\|x\|^2$ as in Section 26. Again this form is positive semidefinite. For unit $x$ and a nonzero pair wedge, project the remaining columns off the pair. The first six projected columns and all seven projected columns are contractions, with nested images. Enlarge those images to a nested six-space and seven-space, adding null directions as needed. Their second exterior powers give upper bounds by the corresponding projections, since the singular values of each projected column map are at most one. The weighted operator is the convex combination with coefficients $4/9,5/9$ of the two exterior operators. Use an adapted orthonormal basis and Section 35, multiplying by the squared norm of the pair wedge, at most one. For zero wedge the incidence vanishes. The same contraction argument at weight one and Section 18 give $B(v)\le(9/4)A(v)$ for a multiple $v$ of a stabilizer vector. We suppress the pair indices here.

Since $\|A\|_{\rm op}\le3$ and $\|B\|_{\rm op}\le1$, the two triangle inequalities give
$$
\sqrt{B(x)}\le\tfrac32\sqrt{A(x)}+
(1+\sqrt{27/4})\|x-v\| .
$$
Consequently $B(x)\le11A(x)+(33/2)\|x-v\|^2$. Indeed $(44/35)(1+\sqrt{27/4})^2<33/2$. For weights of ratio at most ten the averaging in Section 26 applies since $11\gamma\le22/225<1/10$. In particular it is the unweighted sums that are changed to an aligned basis before applying the leg estimate. Thus each alignment cost $33,25,40$ in Section 34 can be multiplied by $11/10$, since the distance multiplier there was fifteen. The direct alternatives at the three large-defect thresholds also remain valid.

Use the same $R,\kappa$, groups and transfers as in Section 34. They depend only on the normalized leading probabilities and the pair coefficients. In all gap comparisons the required multiplier is now at most
$$
1200(7/4)(2/225)(11/10)<21 .
$$
Thus the strict comparisons of that section still suffice. The direct cost is at most $49\gamma Mb\le(1-\tau)Mb$ because $50\gamma\le4/9$. The positive remainder of the commutation reserve gives the orbit assertion by Section 16, including ties among the larger amplitudes. These bounds do not establish the unweighted inequality for arbitrary pairs.

## 37. The exchange test can fail on a real frame

**Proposition.** In dimension sixteen there is a real orthonormal pair with an orthogonal real seven-space such that every skew compression to the seven-space has nullity one, but the exchange form in Section 33 is strictly negative. In fact
$$
-49/10000<\langle h,Th\rangle<-48/10000,\qquad
V=156704195/102364038<3 .
$$
Here $r=1$ in Section 33, so the sufficient condition $\langle h,Th\rangle\ge r-1$ fails. This rules out proving the general bound merely by asserting the sign of that form, even with real data. It does not contradict the pair conjecture.

### Integer data

Take the two matrices $X$ and $U$ with sixteen rows given by
$$
X=\begin{pmatrix}I_7\\ Z\end{pmatrix},\qquad
U=\begin{pmatrix}-Z^{\mathsf T}\\ I_9\end{pmatrix},\qquad
Z=\begin{pmatrix}
1&0&0&-1&-1&-1&-1\\
-1&-1&1&0&1&0&0\\
1&1&0&0&0&1&-1\\
1&1&-1&0&1&0&-1\\
1&1&1&-1&-1&1&-1\\
0&-1&-1&0&0&0&-1\\
-1&-1&-1&1&0&0&-1\\
0&1&0&0&1&1&1\\
0&1&1&0&1&1&1
\end{pmatrix}.
$$
Let $Y$ be any real orthonormal basis of the column space of $X$. Put
$$
\begin{aligned}
x&=U(0,0,-1,-1,2,2,3,0,2)^{\mathsf T},\\
y&=U(-2,1,3,0,-1,3,-2,2,-3)^{\mathsf T}.
\end{aligned}
$$
We have $X^{\mathsf T}U=0$ and $N=\|x\|^2\|y\|^2-(x^{\mathsf T}y)^2=4998$. Use $\alpha=(x\wedge y)/\sqrt N$, the wedge of the oriented orthonormalization of $x,y$.

### Computing the sign

Use labels $s=(u,w)$ with binary inner product $u\cdot w=1$, and the real skew signed permutation $D_s e_i=(-1)^{i\cdot w}e_{i\oplus u}$. Thus $W_s=\mathrm iD_s$ is a valid choice of Hermitian representative. Write $d_s=x^{\mathsf T}D_s y$. For each of the 120 labels form $M_s=X^{\mathsf T}D_sX$. With indices starting at zero set
$$
v_i=(-1)^i\operatorname{pf}((M_s)_{\widehat i,\widehat i}),\qquad z_s=Xv .
$$
The certificate checks $v\ne0$ and $M_s v=0$. A nonzero Pfaffian certifies rank at least six, so the nullity is exactly one. We may divide $z_s$ by any common factor. Since $Y$ and $X$ differ by an invertible change of columns, $Y P_sY^{\mathsf T}$ is the real orthogonal projection on $z_s$, where $P_s$ is the kernel projection in Section 35.

Now $t_s=\mathrm i d_s/\sqrt N$. Right multiplication of every $h_s$ by $Y^{\mathsf T}$ preserves all array inner products, and
$$
h_sY^{\mathsf T}=-\frac{d_s}{\sqrt N}\frac{(D_sz_s)z_s^{\mathsf T}}{z_s^{\mathsf T}z_s}.
$$
Consequently $\langle h,Th\rangle$ is the sum over ordered pairs $s,t$ of
$$
\frac{\chi_s(t)d_s d_t
((D_sz_s)^{\mathsf T}D_tz_t)(z_s^{\mathsf T}z_t)}
{64N(z_s^{\mathsf T}z_s)(z_t^{\mathsf T}z_t)} .
$$
The factor 64 uses one factor of eight from the bracket and one from $T$. The sum of the floors after scaling each term by $10^{12}$ is $-4895129684$. The sum of the ceilings is $-4895115818$. Both comparisons use signed integer division.

### Direct computation of the incidence

Orthogonalize the columns of $X$ without normalizing them. For each pair $p,q$ of the resulting columns and each binary plane direction, add the four-row minors of the matrix with columns $x,y,p,q$ on all parallel planes in increasing row order. Square the sum, divide by $N\|p\|^2\|q\|^2$, and sum over directions and pairs. This is exactly $V$ by the definition of $F$ in Section 2. It gives the fraction in the proposition without using the exchange formula. The two finite computations are reproduced in [Exchange-Sign.py](Exchange-Sign.py) with [expected output](Exchange-Sign.txt).

## 38. A second moment and the best bound from the kernel equations

Keep the notation of Section 35. The negative sign in Section 37 makes a single scalar test inconclusive. One can use all the kernel equations simultaneously. We give both the optimal estimate from these equations and a polynomial lower bound that avoids inversion.

Use the Hilbert direct sum of the spaces $\ker Z_s$ with the same factor $1/m$ as in the bracket. Define the isometry $\mathcal U$ from this sum to arrays of output vectors by $(\mathcal U v)_s=U_s v_s$. Write
$$
C=\mathcal U^* T\mathcal U,\quad R_s=t_s P_s,\quad
\xi=(I-Q)Lw,\qquad D_*=\tfrac13 \xi^*\xi .
$$
An array with $k$ columns is a map from the ordinary coordinate space of dimension $k$ to the indicated array space. In particular products of maps such as $\xi^*\xi$ include the bracket. The diagonal of $D_*$ is $(D_i)$ and its trace is $c$.

**Proposition.** With the inverse taken only on the range, and zero on its orthogonal complement,
$$
D_*\ \succeq\ R^*(I-C)^+R
\ \succeq\ G+R^* C R+\tfrac13 R^* C^2 R .
$$
The first lower bound is attained as a matrix minimum when only $\mathcal U^*\xi=R$, $Q\xi=0$ and $L\xi=3\xi$ are imposed. In particular the pair bound $V\le(k-1)/2$ follows from
$$
\mu+\langle h,Th\rangle+\tfrac13\|C R\|^2\ge1,\qquad h=\mathcal U R .
$$
Here and below the squared norm of a matrix array is the sum over its columns. For the marked bound one can use the sum of the first $k-1$ diagonal entries of either lower bound in place of $(\mu-G_{kk})/3$ in Section 35.

**Proof.** The three equations follow from Section 35, $L^2=3L$ and commutation with $Q$. Let $\Pi=(I-Q)L/3$, an orthogonal projection. For $B=\mathcal U^*\Pi$ we have $BB^*=(I-C)/3$ since $Q\mathcal U=0$. Thus $R=B\xi$ has columns in the range of $BB^*$. The solution $\xi_0=B^*(BB^*)^+R$ lies in the range of $\Pi$, and every column of the difference $\xi-\xi_0$ is orthogonal to every column of $\xi_0$. This proves the minimum and the first inequality by taking Gram matrices. The compression has spectrum in $[-2,1]$. On the support in question the scalar comparison is
$$
\frac1{1-x}-1-x-\frac{x^2}3
=\frac{x^2(2+x)}{3(1-x)}\ge0 .
$$
The possible eigenspace at one is orthogonal to the columns of $R$. Also $R^*R=G$. This proves the proposition. The inverse bound dominates $G/3$. The quadratic polynomial alone can take the value $1/4$ at $x=-3/2$. To retain the bound $G/3$ without inversion, one may instead use $R^*p(C)R$ with
$$
p(x)=1+x+x^2(5+x)/9 .
$$
Indeed $p$ dominates the quadratic on $[-2,1]$, $p(-2)=1/3$ and $9p'(x)=9+10x+3x^2>0$. The residual $1/(1-x)-p(x)$ equals $x^2(x+2)^2/(9(1-x))$.

For a simple pair there is a further option. Let $J$ be the projection onto its span. Then $J\xi=0$ by alternation in Section 33. Use $(I-Q-J)L/3$ for $\Pi$ and replace $C$ throughout the matrix bounds by
$$
C'=C+\mathcal U^* J L\mathcal U .
$$
Indeed $BB^*=(I-C')/3$ is again a positive contraction. The trace of the linear term gains $\|JLh\|^2/3$. The proof of minimality now includes $J\xi=0$. These minima concern relaxations of the exterior problem. A minimizer for the linear conditions need not arise from a four-form.

### Exact comparison on the negative example

For Section 37 put $r_s=z_s^{\mathsf T}z_s$ and
$$
b_s=\sum_t \chi_s(t)d_t
((D_s z_s)^{\mathsf T}D_tz_t)\, z_t/r_t .
$$
Using the unit kernel vector $Y^{\mathsf T}z_s/\sqrt{r_s}$ in each fiber, the entries of $C$ are the signed inner products of $D_s z_s/\sqrt{r_s}$ divided by eight. Right multiplication by $Y^{\mathsf T}$ preserves the Gram inner products of the rows of $R$ and $C R$. Consequently
$$
\|C R\|^2=\sum_s\frac{\|b_s\|^2}{8^3 N r_s} .
$$
The [integer check](Kernel-Moment.py) uses the least common multiple of all the $r_s$ to clear denominators. The floors of the first moment, the second moment and their combination with coefficients $1,1/3$, in units of $10^{-12}$, are respectively
$$
-4895122745,\qquad 144655442389,\qquad 43323358052 .
$$
See the [expected output](Kernel-Moment.txt). Thus the polynomial test proves $c>1.043$ on this input, despite the negative exchange. The stronger numerical value obtained by summing plane minors in Section 37 is consistent with the test. No uniform sign assertion for the correction is required.

## 39. An interval through 17/30

**Theorem.** On arbitrary registers the ordered maximum at rank nine and the equality orbit of Section 16 hold when
$$
30t^2\le17\nu_7^2 .
$$
In particular the ratio is between squared amplitudes. There is no condition on the first seven amplitudes. We give an allocation proof which uses Section 35 directly.

Use the normalization of Section 29, (AA) and $A_{ij}=3-V_{ij}(5/9)$ as in Section 36. It suffices to let $0<\gamma=\tau-5/9\le1/90$. Thus $E_{ij}=\gamma B_{ij}-A_{ij}$ with $A_{ij}\ge0$. Write
$$
H=156/7,\quad x_0=15/8,\quad
R=(p_0p_1+p_0p_2+p_1p_2)/M,\quad x=p_0/p_1,\quad y=p_1/p_2 .
$$
Only in this section $H$ denotes a number.

### Sharpening the alignment estimates

For $j=1,3$ take the Clifford coordinates and the selected set of $j$ positions of Section 23. Let $z$ be the sum of the squared principal sines, $J_j=J(F_j,F_j)$, and $u=z(1-z)$. When $z\le1/2$ we have
$$
J_j\ge u(3/2-4u).
$$
Indeed every diagonal Pauli has absolute trace against $F_j$ at least $1-2z$, since the trace on the selected positions is an odd integer and each of the two diagonal error sums is $z$. The sum of the leakages over the diagonal Paulis divided by the register dimension is the squared off-diagonal norm of $F_j$, by diagonal averaging. This norm squared is at least $2u$ by Section 34. For the other Paulis the leakage is at least $1/2$ by the choice of coordinates, and their squared traces divided by the dimension sum to the same squared off-diagonal norm. Use the identity for $2J_j$ in Section 23. This gives the displayed bound.

We suppress $\gamma$ in the following list, and use the maximum weight $w$ of each group.

* A pair at zero costs at most $12wJ_1$.
* Pair $01$ costs at most $(25/2)wJ_2$. The group $02,12$ costs at most $25wJ_2$.
* All three pairs in the leading triple cost at most $25wJ_3$.

Use a ratio at most ten between positive weights within each group. For the single pair at zero the triangle inequality of Section 36 gives $B\le90A+(27/2)\|x'-v\|^2$, with $x'$ the variable leg. For the other claims use $B\le9A+18\|x'-v\|^2$. In fact the squared distance coefficient with multiplier $a$ on $A$ is at most $(1+\sqrt{27/4})^2a/(a-9/4)$. As in Section 26 bound the weighted sum by the unweighted sums before changing basis. We have $90\gamma\le1$ and $9\gamma\le1/10$ respectively.

At odd rank use the direct estimate $B\le1$ if $J_1\ge1/12$ or $J_3\ge3/25$, respectively. Otherwise $z\le4J_j<1/2$. The quadratic in $u$ is concave. Its values at $1/4$ and at $z_0(1-z_0)$ both exceed the applicable threshold, for $z_0=3/40$ at rank one and $7/50$ at rank three. Hence $z<z_0$ and
$$
J_j\ge z(1-z_0)(3/2-4z_0(1-z_0)).
$$
The line costs squared distance $z$ and the rank-three polar alignment costs at most $21z/20$ by Section 34. Multiplying by $27/2$ and $18$, respectively, gives the claimed constants. At rank two use the direct estimate for $J_2\ge2/25$. Otherwise Section 34 bounds the polar cost by $5J_2/(2c_0(1+\sqrt{c_0}))$, with $c_0>47/50$. Multiplication by $18$ gives less than $25J_2$. For the internal pair average its two leg estimates, which halves this bound. For the three internal pairs each leg occurs twice with multiplier one half.

### Allocation by triples

When $R\le H$ use the direct estimate on every term. Otherwise put
$$
\kappa=(R-H)/(R-D),\qquad L=(xy+x+1)/\sqrt x .
$$
The constant $D$ below is an upper bound on an unallocated coefficient sum in units of $M$ when it is positive. Recall $R\le L\sqrt{p_2/p_3}$, so $p_2\ge\max(1,R^2/L^2)$. Charge the fraction $1-\kappa$ directly and allocate the fraction $\kappa$ as follows, suppressing $\kappa\gamma$ in the costs.

If $x\ge x_0$, use $D=15/2$. For $x<4$ allocate $01,02$ at rank one, costing at most $12x(1+1/y)p_1^2J_1$. For $x\ge4$ allocate all pairs at zero, costing at most $72x p_1^2J_1$. First allow a transfer if $p_1p_2>(11/2)M$. In that case $p_2>x(11/2)^2p_3>56p_3$. For $y\ge2$ transfer $c_{12}$ from $02$ to form a group with $12$ at cost at most $25p_1^2J_2$. For $y<2$ take the same weight also from $01$ to form a triple at cost at most $50p_2^2J_3$. The transfers are possible because $d_0\ge x_0d_1$ and $5x_0/7>1$. Omit any zero weight. The residual unallocated sum on each triple is at most $DM$. Indeed each unallocated pair other than $12$ costs at most $2M$ since $p_1p_3\le M$ and $p_0p_3\le\sqrt x M$ when $x<4$. In a triple containing an unallocated $12$ its two companions are either already allocated or cost at most $M$ each.

If $x<x_0$ and $y\ge2$, use $D=9/2$. Allocate $01$ and the group $02,12$ at rank two, omitting the latter if $d_2=0$. Its weight ratio is at most $(7/5)(2x_0-1)$ since $p_1\ge2$. The cost is at most $(25/2)x(1+2/y)p_1^2J_2$. Each remaining pair costs at most $\sqrt{x_0}M<3M/2$.

If $x<x_0$ and $y<2$, take $D=0$. Here $H^2>21L^2$, so $p_2>21p_3$ and the weight ratio is at most $(7/5)2x_0(21/20)<10$. Allocate the three internal pairs at rank three, costing at most $25xy^2p_2^2J_3$. With this choice of $D$ the direct cost must be checked on each triple after combining both fractions. On $012$ it is at most $(1-\kappa)RM=HM$. On a different triple at most one internal pair remains with fraction $1-\kappa$. Its direct cost is at most $(6/7)HM$ since $p_0p_1/(RM)\le6/7$ by $y<2$. Two external pairs cost at most $3M$ together and $(6/7)H+3\le H$. With no internal pair the bound is $9M/2$.

In the first two cases $(1-\kappa)R+\kappa D=H$. Hence in all cases the direct contribution after the factor $7/4$ is at most $(7/4)\gamma HMb\le(1-\tau)Mb$, since $(1+7H/4)/90=4/9$.

### Verifying the charges

A listed cost $C_0J_j$ is paid if $(45/2)\kappa C_0\le(p_{j-1}-p_j)^4$. Indeed $1156(7/4)\gamma<45/2$. The transfers obey
$$
(45/2)25\cdot16<112^2,\qquad
(45/2)50(56/55)^4<56^2 .
$$
For the other charges put
$$
a=\frac4{27H(H-D)},\qquad b_0=\frac{256}{3125H^3(H-D)} .
$$
The differentiation in Section 34 bounds $\kappa/R^2,\kappa/R^4$ by these two numbers. In the last case of the allocation the ratio to check is at most
$$
(45/2)25\cdot4x_0 b_0 L(x_0,2)^4(21/20)^4<0.935 .
$$
In the first two cases use $\kappa/p_1^2\le\min(aL^2,b_0L^4)/y^2$. Multiply this minimum by $45/2$ and by the corresponding factor
$$
\frac{12x(1+1/y)}{(x-1)^4},\qquad
\frac{72x}{(x-1)^4},\qquad
\frac{25x(1+2/y)}{2(1-1/y)^4}.
$$
The same monotonicity in $x$ as in Section 34 reduces to $x_0,4,x_0$ respectively. Use $b_0$ up to $y=17$ and $a$ thereafter. For the first interval the maximum is at an endpoint by convexity in $\log y$ for the first two factors. For the third use convexity in $\log(y-1)$ since the variable part is $y(y+2)(xy+x+1)^4/(y-1)^4$. On the second interval all products are nonincreasing. The ceilings in thousandths at the lower endpoint, at $17$ with $b_0$, and at $17$ with $a$, are respectively
$$
(126,657,917),\qquad(17,246,166),\qquad(962,449,626).
$$
The [rational checks](Gap-Estimates.py) reproduce the comparisons with [these outputs](Gap-Estimates.txt).

There is at most one combined charge at each rank. Section 5 therefore pays them from $J(C,C)/1156$. The positive remainder $1/1152-1/1156$ in (AA) permits the equality argument of Section 16, including ties. The theorem does not require the unweighted conjecture and does not settle it.

## 40. A nonlinear deficit for a marked column

Use $D_*$ from Section 38 and $G$ from Section 35. An estimate which needs only matrices of size $k$ after averaging is
$$
D_*\succeq G(3I-2G)^{-1} .
$$
In particular, for odd $k\ge3$, with marked incidence $B$ as in Section 35,
$$
d\ge\frac{B}{9-(6+2/(k-1))B}.
$$
Thus the weighted pair bound at $5/9$ is strict whenever $B>0$. For seven remaining columns the individual test extends to
$$
\tau\le\frac12+\frac{1}{18-(38/3)B}.
$$
If $B=0$ every weight up to one is admissible. For positive $B$ this is a condition on the frame, not a larger interval independent of the frame.

**Proof.** Triple completion and polarization give $w^*Lw=I$ and
$$
(Qw)^*L(Qw)=I-D_*,\qquad ((I-Q)w)^*\xi=D_* .
$$
For the first identity apply the unit three-form argument to every unit vector of the frame space. The conjugation in $W_s\bar Y$ amounts to conjugating the column coefficients, which preserves their norm. Since $L\le3I$ and $w^*w=I$, the Gram matrix of $(I-Q)w$ is bounded above by $(2I+D_*)/3$. The Gram matrix of $\xi$ is $3D_*$. Under $\mathcal U^*$ both maps have image $R$, by the kernel equations. Subtracting the Gram matrix of their projections onto the range of $\mathcal U$ and increasing the first diagonal block gives
$$
\begin{pmatrix}
(2I+D_*)/3&D_*\\
D_*&3D_*
\end{pmatrix}
\succeq
\begin{pmatrix} G&G\\G&G\end{pmatrix}.
$$
Test this on $(f,x-f)$ with $f=3D_*(I+2D_*)^{-1}x$. The right side evaluates to $x^*Gx$ and the left to $x^*3D_*(I+2D_*)^{-1}x$, as seen in an eigenbasis of $D_*$. Thus $3I-2G\succeq3(I+2D_*)^{-1}$. Inverting these positive definite matrices proves the claim. No simultaneous diagonalization of $G$ and $D_*$ is used.

The function $F(v)=v/(3-2v)$ is increasing and convex on $[0,1]$. For each diagonal entry, applying scalar Jensen to the spectral decomposition gives $D_i\ge F(G_{ii})$. At the marked entry $D_k=1-B$, so $1-G_{kk}\ge B/(3-2B)$. Since $\operatorname{tr}G\ge1$, a second application of Jensen to the other entries gives
$$
d\ge(k-1) F\left(\frac{B}{(k-1)(3-2B)}\right).
$$
This is the stated estimate. Insert it into the exact weighted count in Section 35. The trace inequality $c\ge\operatorname{tr}F(G)$ also implies the complex scalar estimate of that section by Cauchy-Schwarz with weights equal to the eigenvalues of $G$. It still permits $c<1$ as a lower bound if the mean kernel projection is spread over several directions.

## 41. An odd-dimensional bound for a specified pair

**Theorem.** Let $x,y$ be orthonormal in a qubit register. Let $Y$ have odd dimension $k$, be perpendicular to this pair and have an orthonormal basis $u_1,\ldots,u_k$. Use the unweighted pair mass $V$ of Section 30. Define
$$
3a^3-9a^2+a+1=0,\quad 0<a<1,\qquad
c_* = 1-\frac{(1-a)^2}{2a}.
$$
Then
$$
k-2V>c_*>0.624122,\qquad V<3.187939\quad (k=7).
$$
The estimate allows complex coordinates. It uses a decomposable unit two-form. The estimates for arbitrary two-forms in Sections 33 and 35 remain separate. This result does not give $V\le3$.

### An identity on a rectangular block

The cases $k=1$ and $D-2-k=1$ follow immediately from triple completion. Indeed the mass going from $Y$ to the rest of the complement of the pair is $c=k-2V$ and is one in either case. Write $C$ for that rest. In an orthonormal basis beginning with $x,y$ use unitary congruence for the skew Paulis. In this basis the matrix $W_s$ means $U^*W_s\bar U$ with $U$ the basis change. Set
$$
W_s=\begin{pmatrix} t J&-B^{\mathsf T}\\ B&R\end{pmatrix},
\quad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\quad
p=|t|^2,\quad b=|t|,\quad \delta=1-p .
$$
All four of $B,R,t,p$ depend on $s$. For a matrix on the complement of the pair, use a subscript $CY$ for the block with rows in $C$ and columns in $Y$. Put
$$
w=(tR)_{CY},\qquad \xi=(tR-BJB^{\mathsf T})_{CY}.
$$
These are the restrictions of the arrays in Section 33 to this block. In particular $\xi=Lw$, as can also be checked by the three pairings in the four-form. The exterior projector is unchanged by expressing all its vectors in the new basis. One must transform both legs by congruence here, even for nonreal coordinates. With the bracket of Section 2,
$$
[\|\xi\|_F^2]=3c,\qquad
[\operatorname{Re}\operatorname{tr}(w^*\xi)]=c,\qquad [p]=1 .
$$
The first identity sums triple completions going outside $Y$ and the second uses $L^2=3L$. Thus the average of the following quantity, for any fixed $q$ in $[0,1]$, is $(1+2q)c$:
$$
M_q=q\|\xi\|_F^2+(1-q)\operatorname{Re}\operatorname{tr}(w^*\xi).
$$

### Compression to a skew contraction

If $p=0$, then $M_q\ge0$. If $p=1$, then $B=0$ and $R$ is unitary and skew. Its compression to $Y$ has a kernel, giving $M_q\ge1$. Otherwise $B^*B=\delta I_2$. Write
$$
G=BJB^{\mathsf T}/\delta,\qquad F=R+\bar t G .
$$
Unitarity gives $R\bar B=-\bar t BJ$, so $F\bar B=0$ and $FF^*=I-BB^*/\delta$. Thus $F$ acts as a skew unitary on the orthogonal complement of the plane $K=\operatorname{ran} B$, in congruence coordinates. We have $\xi=(tF-G)_{CY}$ and $w=(tF-pG)_{CY}$.

Take principal coordinates of $K$ against $Y$. In $Y$ write $P=\operatorname{diag}(r,s,0,\ldots,0)$ for the compression of the plane projector, with $0\le s\le r\le1$. The block $G_{YY}$ equals $\sqrt{rs}\,J$ on the first two coordinates up to a unit scalar and is zero elsewhere. Also
$$
F_{YY}=D_0 Z D_0,\qquad D_0=(I-P)^{1/2}
$$
for a skew contraction $Z$ of size $k$. Indeed the projections of the chosen basis of $Y$ onto $K^\perp$ are mutually orthogonal, of lengths given by $D_0$. Normalize the nonzero projections and compress the unitary on $K^\perp$, filling zero rows and columns with zeros.

In the full columns on $Y$, orthogonality of $F$ and $G$ gives the total $pk+q\delta(r+s)$ before subtracting the $YY$ block. The subtracted expression is
$$
p\|D_0 Z D_0\|_F^2+2(p+q\delta)rs
 -(1+p+q\delta)\operatorname{Re}\operatorname{tr}
 ((tD_0 Z D_0)^*G_{YY}) .
$$
It is convex as a real function of $Z$. By skew normal form, any odd skew contraction is a convex combination of matrices with all paired singular values one and just one zero. In fact replace each block $\sigma J$ by a random sign times $J$ with mean $\sigma J$, retaining a single zero coordinate, then undo the congruence. It therefore suffices to give the same lower bound on $M_q$ at these matrices.

Write $ZZ^*=I-vv^*$ with $v$ unit and $z=|Z_{12}|$. Then $|v_1|^2+|v_2|^2\le1-z^2$. To see this, the leading two by two block times its adjoint is $z^2 I_2$ and is bounded above by the corresponding block of $ZZ^*$. In the expansion
$$
\|D_0 Z D_0\|_F^2
=k-1-2r(1-|v_1|^2)-2s(1-|v_2|^2)+2rs z^2
$$
we may therefore replace $r|v_1|^2+s|v_2|^2$ by $r(1-z^2)$ for an upper bound.

### Scalar extremum

Set
$$
l=r+s-2rs,\quad g=2\sqrt{rs(1-r)(1-s)},\quad h=r-s,
\quad A=1+q\delta/p,\quad B_0=(1+p+q\delta)/b .
$$
Substitution gives
$$
M_q/p\ \ge\ 1+(A+z^2)l-(1-z^2)h-B_0 zg .
$$
Here $h^2+g^2=l^2$ and $l+g\le1$ by Cauchy-Schwarz. Put $m_b=\max(0,(B_0-A-1)/2)$. We claim $M_q/p\ge1-m_b$. Indeed it suffices that
$$
(A+z^2+m_b)^2\ge (1-z^2)^2+(B_0z-m_b)_+^2.
$$
Apply Cauchy-Schwarz to $(h,g)$ and use $m_b(l+g)\le m_b$. When $B_0z\le m_b$ the scalar inequality is immediate. Otherwise the difference is
$$
(A+m_b)^2-1-m_b^2+2B_0m_b z+
       (2A+2m_b+2-B_0^2)z^2 .
$$
It is increasing or concave, and its values at zero and one are nonnegative by $A\ge1$ and $A+1+2m_b\ge B_0$.

In particular, with zero loss assigned at $b=0,1$,
$$
(1+2q)c\ge 1-[p\,m_b],\qquad
m_b=\frac{(1-b)^2}{2b^2}\big((1-q)b-q\big)_+
\quad(0<b<1).
$$
This also gives a test retaining the actual pair coefficients at all skew labels. The cubic in the theorem is positive at zero and negative at one. Its derivative decreases on this interval and changes sign once, so the root there is unique. Choose $q=(a+a^2)/(2+a+a^2)$. Differentiation on the positive branch gives derivative with sign $2q-(1-q)(b+b^2)$, hence the maximum occurs only at $a$. The identity $(1-a)^2(1+3a)=4a^2$ gives $1-m_a=(1+2q)c_*$. Equality in the averaged bound would require $p=a^2$ on every nonzero label of the pair. This is impossible since $[p]=1$ would make $a^2$ rational and the cubic would then give $a=(9a^2-1)/(3a^2+1)$ rational. The rational root test excludes this. Substitution brackets $a$ between $4308702/10^7$ and $4308703/10^7$, proving the decimal claims.

### A check using the off-diagonal block alone

Let $e=[\|w\|_F^2]$. On $Y$ take $P_s$ to be the full kernel projection of the skew compression as in Section 35. The reflected block $w(2P_s-I)$ has the same norm as $w$. Its real inner product with $\xi$, after averaging, is $2\mu-c$. Indeed the component of $\xi$ on the original pair vanishes by alternation, and the kernel equation gives $[\operatorname{tr}(P_s w^*\xi)]=\mu$. Thus
$$
3ce\ge (2\mu-c)^2 .
$$
This second test requires neither principal coordinates nor the scalar extremum. Both tests are compatible with a negative exchange in Section 37.

## 42. A uniform interval through 46/81

**Theorem.** The ordered maximum and the equality orbit in Section 16 hold on arbitrary registers at rank nine if
$$
81t^2\le46\nu_7^2 .
$$
The proof uses the nonlinear deficit in Section 40 and the allocation in Section 39. It does not require the unweighted estimate of Section 41.

Take $0<\gamma=\tau-5/9\le1/81$, and use $A_{ij},B_{ij},E_{ij}$ from Section 39. If $B=B_{ij}$ then Section 40 gives
$$
A_{ij}=(d-B/9)/2\ge19B^2/486,\qquad
E_{ij}\le\gamma B-(19/486)B^2\le 3\gamma/38 .
$$
The last estimate is the maximum of the quadratic with $\gamma\le1/81$. This saving allows a lower cutoff in the rank-three alignment.

### Alignment

Retain the costs $12wJ_1$ per pair, $(25/2)wJ_2$ for the internal pair and $25wJ_2$ for the group of two. The new rank-three cost is $15wJ_3$. As in Section 39 we suppress $\gamma$ and use maximum weight $w$. Require weight ratios at most nine. In the single-leg estimate with multiplier $81$ on $A$ the squared distance coefficient is less than $27/2$ since $(1+\sqrt{27/4})^2<259/20$. The other estimates use multiplier nine and squared distance coefficient eighteen, so $9\gamma\le1/9$ suffices for the unweighted sums. This justifies the unchanged costs by the proof of Section 39.

If $J_3\ge1/60$ use the quadratic bound on the three terms separately, since $9/38<15/60$. Otherwise $z\le4J_3<1/15$ in the notation of Section 39. The bound there gives
$$
J_3\ge z(14/15)(3/2-4/15)>z .
$$
Hence $z<1/60$, the polar cost is at most $(101/100)z$, and $J_3\ge z(59/60)(3/2-4/60)$. Multiplication of the polar cost by eighteen now gives less than $15J_3$ for $z>0$, and the zero case is immediate.

### Two choices of the top separation

Take $H=20$, $y_0=17/8$ and use $x_0=13/8$ for $y\le4$ and $x_0=79/40$ for $y>4$. Use $R,L,M,x,y$ from Section 39. When $R\le H$, use the direct bound. Otherwise $\kappa=(R-H)/(R-D)$, with $D$ given below. The direct allowance is sufficient since $(1+7H/4)/81=4/9$.

- If $x\ge x_0$ use $D=15/2$. Apply the first allocation of Section 39 with its original transfer threshold $(11/2)M$ and its original transfer split at $y=2$. In a transfer $p_2>x(11/2)^2p_3>49p_3$, and $5x_0/7>1$ guarantees the necessary weights. For $y\ge2$ the group has common weight $c_{12}\le p_1p_2\le p_1^2/2$ and $p_1>98p_3\ge98$. For $y<2$ the triple has weight at most $2p_2^2$. Thus the two transfer costs are affordable because
$$
25\cdot25\cdot8<98^2,\qquad
25\cdot50(49/48)^4<49^2 .
$$
- If $x<x_0$ and $y\ge y_0$, use $D=9/2$ and the second allocation of Section 39. The ratio is at most $(7/5)(2x_0-1)<9$, and an external pair costs at most $\sqrt{x_0}M<3M/2$.
- Otherwise $D=0$ and $x_0=13/8$. Since $H^2>17L(x_0,y_0)^2$ we have $p_2>17p_3$, so the ratio is at most $(7/5)x_0y_0(17/16)<9$. Allocate the three internal pairs at rank three. The direct contribution on $012$ is at most $HM$ in the same units as Section 39. On any other triple containing one internal pair, use $p_0p_1/(RM)\le y/(y+1)\le17/25$ and $(17/25)H+3<H$. With none the direct cost is at most $9M/2$.

### Endpoint verification

The charge multiplier may be taken to be $25$ since $1156(7/4)/81<25$. In the last case the ratio is at most
$$
25\cdot15\,x_0y_0^2\,\frac{256L(x_0,y_0)^4}{3125H^4}
  (17/16)^4<1 .
$$
In the first two cases repeat the three factors at the end of Section 39, replacing $45/2$ by $25$. For clarity, after the monotonicity reduction in $x$ the three functions to multiply by $\min(aL^2,b_0 L^4)/y^2$ are
$$
\frac{300x(1+1/y)}{(x-1)^4},\qquad
\frac{1800x}{(x-1)^4},\qquad
\frac{625x(1+2/y)}{2(1-1/y)^4}
$$
where $a=4/(27H(H-D))$, $b_0=256/(3125H^3(H-D))$. For the first two, $L^2$ has derivative of its logarithm with respect to $\log x$ at most one, so even $xL^4/(x-1)^4$ decreases. For the third $L$ increases for $x\ge1$. Use the following endpoints, closing intervals on both sides even if only one branch includes the endpoint.

| Factor | $x$ | Endpoints for $b_0L^4$ | Start for $aL^2$ |
| --- | --- | --- | --- |
| First | $13/8$ | $1,4$ | unused |
| First | $79/40$ | $4,35/2$ | $35/2$ |
| Second | $4$ | $1,12$ | $12$ |
| Third | $13/8$ | $17/8,4$ | unused |
| Third | $79/40$ | $4,35/2$ | $35/2$ |

The first two products on the finite intervals are Laurent polynomials in $y$ with nonnegative coefficients, hence convex in $\log y$. For the third use the positive Laurent polynomial in $y-1$ of Section 39. For the unbounded intervals every factor left after writing $L^2/y^2$ as a square of a decreasing function is nonincreasing. Each endpoint gives a value strictly below one by direct substitution. The [exact checks](Odd-Compression.py) list the [rational comparisons](Odd-Compression.txt). The charges use at most one combined allocation at each rank, leaving the same strict commutation reserve as in Section 39. This completes the equality argument too.

## 43. Two complementary cuts for a marked column

Let the initial two-form be a specified orthonormal pair $x\wedge y$. With $B$ and $d$ as in Section 35, set
$$
\alpha=\frac{279}{500}.
$$
For every odd $k\ge3$ we have
$$
\frac{1031}{50}d\ge \frac{359}{150}B+\frac76 B^2,\qquad
\frac{k-1}2-V_\alpha\ge\frac{B^2}{36} .
$$
In particular $\alpha>5/9$. This improvement uses decomposability. Section 35 continues to apply to general unit two-forms.

### A contraction between cuts

Use the congruence coordinates of Section 41. On the whole complement of $x,y$ write $w=tR$ and $\xi=tR-B_0 J B_0^{\mathsf T}$, denoting the rectangular block of that section by $B_0$ to distinguish it from the marked incidence. When $0<p<1$ we have $w=tF-pG$ and $\xi=tF-G$ in the notation of its compression argument. Their two orthogonal summands give
$$
w^*\xi=pI,\qquad \sigma_{\min}(\xi)\ge\sqrt p .
$$
These relations hold also for $p=1$. If $P$ is a diagonal coordinate projection, the commutator identity
$$
Pw-wP=-p(\xi^*)^{-1}(P\xi^*-\xi^*P)(\xi^*)^{-1}
$$
therefore gives $\|Pw-wP\|_F\le\|P\xi-\xi P\|_F$. For $p=0$ the estimate is immediate since $w=0$. Both matrices are skew, so this inequality compares the norms of either rectangular cut, with no factor of two.

Write $e$ for the last coordinate of $Y$ and $N$ for the isometric inclusion of the other $k-1$ coordinates, so $NN^*=I-ee^*$ in $Y$. Let $C$ denote the rest of the register after removing the pair and $Y$. In the array norm of Section 33 put
$$
X=w_{CY}N,\quad T=\xi_{CY}N,\qquad a=[p\|Z_s e\|^2].
$$
Here $Z_s=R_{YY}$ is the unscaled skew compression of Section 35. By triple completion and $L^2=3L$,
$$
\|T\|^2=3d,\quad \operatorname{Re}\langle X,T\rangle=d,
\quad [\|\xi_{YY}e\|^2]=3B,\quad a\ge B/3 .
$$
The mixed identity uses $T=LX$, since the cut is fixed across the labels. Apply the commutator estimate with projection onto $N$ inside the complement of the pair. The extra row of the cut is $e$, giving
$$
\|X\|^2\le 3d+3B-a .
$$

### The kernel component and the two removed rows

At each label choose a unit vector $u\in\ker Z_s$ parallel to the projection of $e$ onto the kernel if that projection is nonzero. Otherwise any unit kernel vector suffices. Put
$$
s_0^2=1-|u^*e|^2,\qquad m=[p s_0^2] .
$$
By Section 40, $m=1-G_{kk}\ge B/(3-2B)$, now with $G$ the averaged kernel matrix. Moreover $a\le m$ since $Z_s u=0$.

Return temporarily to all rows outside $Y$. In these coordinates let $U$ consist of the columns of the full unitary skew matrix indexed by $Y$. Split the array $tUu u^*N$ into its pair rows $h$ and its $C$ rows $g$. Its $Y$ rows vanish. Write $r=\|h\|^2$. Section 35 gives
$$
\|g\|^2=m-r,\quad \langle g,T\rangle=m,\qquad
\|T-g\|^2=3d-m-r .
$$
Indeed the full alternating array has zero pair rows, and its projection onto $Uu$ is $tUu u^*N$. This explains why simply omitting the pair rows of the kernel vector could lose part of the estimate.

Let $D$ be the two pair rows of $U$, and put $\Delta=\xi-w$ on the full complement of the original pair. In particular $D=-B_{0,Y}^{\mathsf T}$, with $B_{0,Y}$ denoting the rows of $B_0$ in $Y$. We need three identities on columns in $Y$. A subscript $:Y$ keeps all rows of the complement. Unitarity and the two-plane decomposition in Section 41 give
$$
\begin{aligned}
w_{:Y}^*\Delta_{:Y}&=pD^*D,\\
\Delta_{:Y}^*\Delta_{:Y}&=(1-p)D^*D,\\
\xi_{:Y}^*\Delta_{:Y}&=D^*D .
\end{aligned}
$$
Indeed $w_{:Y}^*w_{:Y}=p(I-D^*D)$, while the second identity uses $B_0^*B_0=(1-p)I$. These formulas include $p=0,1$.

By isometry,
$$
\operatorname{Re}\langle X,g\rangle=m-M,\qquad
M=[p\,\operatorname{Re}\langle DNN^*u,Du\rangle] .
$$
Here the inner product inside the bracket is the ordinary vector product. By the third identity $M$ is the sum over the two row blocks $Y,C$ of the averaged products of $\xi_{:Y}NN^*u$ and $\Delta_{:Y}u$, taking real parts with weight $p$.

### The two products

For the $Y$ rows write $\lambda=e^*u$, $v=e-u(u^*e)$ and set
$$
H=\Delta_{YY} NN^*u,\quad z=\lambda w_{YY}e,\quad
b=\lambda(\xi_{YY}-3w_{YY})e .
$$
As $w_{YY}u=0$, the two vectors are $H-z$ and $H+2z+b$. Completing the square gives
$$
\operatorname{Re}\langle H-z,H+2z+b\rangle
=\tfrac18\|3H+b\|^2-2\|z-(H-b)/4\|^2 .
$$
Now $\|Dv\|^2\le s_0^2-\|Z_s e\|^2$ and $NN^*u=s_0^2u-\lambda v$. Using $s_0^2+|\lambda|^2=1$ and Cauchy-Schwarz gives
$$
[p\|H\|^2]\le [p\|DNN^*u\|^2]\le r+m-a.
$$
Also $[p\|b\|^2]\le 9a-3B$ by the label projection identity on the marked column. Thus the contribution from $Y$ is at most
$$
\tfrac18\big(3\sqrt{r+m-a}+\sqrt{9a-3B}\big)^2
\le\tfrac94(r+m-B/3).
$$

On the $C$ rows the first vector is $T N^*u$. Split $T=g+(T-g)$ and put $\epsilon=3d-m-r$. Since $gN^*u=s_0^2w_{CY}u$, the first identity for $\Delta$ bounds the contribution of $g$ by $[p^2s_0^2\|Du\|^2]\le r$. For the remainder use
$$
[p^2s_0^2\|\Delta_{CY}u\|^2]
\le [p^2(1-p)s_0^2\|Du\|^2]\le r/4 .
$$
The remaining product is at most $\sqrt{r\epsilon}/2\le(r+\epsilon)/4$. It follows that
$$
d\ge m-\tfrac94(r+m-B/3)-r-\tfrac14(r+\epsilon)
     -\sqrt{(3d+3B-a)\epsilon}.
$$
For the final radical use the upper bound $(3d+3B-a)/25+25\epsilon/4$. Substitution gives
$$
\frac{1031}{50}d\ge\frac{21}4m+3r+\frac34 B-\frac{3B-a}{25}.
$$
Now use $m\ge B/3+2B^2/9$ and $a\ge B/3$. In particular $d\ge(29/250)B+B^2/18$. The weighted count in Section 35 proves the assertion.

## 44. A uniform interval through 57/100

**Theorem.** The ordered maximum and the complete equality orbit in Section 16 hold at rank nine on arbitrary registers whenever
$$
100t^2\le57\nu_7^2 .
$$
This statement concerns a ratio of squared amplitudes.

For $\tau\le\alpha$ use Section 43 in the direct comparison of Section 29. Otherwise replace $5/9$ by $\alpha$ in the definition of $A_{ij}$ and set $\gamma=\tau-\alpha$. By Section 43 the inequalities
$$
0<\gamma<1/81,\qquad
E_{ij}=\gamma B_{ij}-A_{ij},\qquad A_{ij}\ge B_{ij}^2/36
$$
still hold. The allocation of Section 42 is unchanged once the following two estimates have been checked.

First, the direct allowance holds since $36\gamma\le1-\alpha$, or equivalently $(7/4)20\gamma\le1-\tau$. Second, in the extension to a varying leg in Section 36 every nonzero pair wedge remains decomposable after normalization. The same nested six-space and seven-space argument thus gives a positive semidefinite form $A$ at weight $\alpha$. With a stabilizer leg Section 18 still gives $A\ge(1-\alpha)B$. Put $h=1/(1-\alpha)$. The distance coefficient with multiplier $b$ on $A$ is at most
$$
(1+\sqrt{3h})^2 b/(b-h).
$$
It is below $27/2$ at $b=81$ and below $18$ at $b=9$. For instance $h<227/100$ and $\sqrt{3h}<261/100$. This proves the required distance estimates without changing any weight ratio.

For the rank-three cutoff use $J_3\ge1/40$ as the direct case. Indeed $E_{ij}\le9\gamma^2$ and $27\gamma<15/40$. Otherwise $z\le4J_3<1/10$ in the notation of Section 39, so $J_3\ge z(9/10)(3/2-4/10)=(99/100)z$. Hence $z<1/39$. The polar cost is at most $(101/100)z$ and $18(101/100)<15(38/39)(3/2-4/39)$. This recovers the cost $15J_3$. All transfer and endpoint comparisons in Section 42 now apply, and the commutation reserve is still strictly positive. This proves the equality assertion as well. The [rational comparisons](Marked-Cut.py) have [exact outputs](Marked-Cut.txt). No restriction on the largest seven amplitudes has been imposed.

## 45. Removing the kernel component from both factors

**Theorem.** For the wedge of an orthonormal pair and every odd $k\ge3$, in the notation of Section 43,

$$
557d\ge 65B+\frac{280}{9}B^2,\qquad
\frac{k-1}{2}-V_{311/557}\ge \frac{140}{5013}B^2.
$$

In particular, at rank nine on arbitrary registers the ordered maximum and the full equality orbit of Section 16 hold if $3342t^2\le1907\nu_7^2$.

**Proof.** Use the arrays $X,T,g$ and the real scalar $M$ of Section 43. Up to the estimate on the two row blocks we need just

$$
M\le\frac94(r+m-B/3)+r+\frac14(r+\epsilon)
=\frac{13r+8m-3B+3d}{4},
\qquad \epsilon=3d-m-r.
$$

The projection onto the kernel determines the mixed product with $g$ in each factor. Indeed

$$
\operatorname{Re}\langle X,g\rangle=m-M,\quad
\operatorname{Re}\langle g,T\rangle=m,\quad
\|g\|^2=m-r .
$$

Subtract $g$ from **both** factors. Expanding the product and using the bound on $\|X\|^2$ gives

$$
\begin{aligned}
d&=m-M+r+\operatorname{Re}\langle X-g,T-g\rangle,\\
\|X-g\|^2&\le3d+3B-a-m+2M-r,\qquad
\|T-g\|^2=\epsilon .
\end{aligned}
$$

The mixed product is bounded below by $-\|X-g\|^2/26-13\epsilon/2$, by expanding the squared norm of $(X-g)+13(T-g)$. Multiply the first line by $26$ and collect terms. This gives

$$
\begin{aligned}
536d&\ge196m+196r-28M-3B+a,\\
557d&\ge140m+105r+18B+a .
\end{aligned}
$$

Use $r\ge0$, $a\ge B/3$ and $m\ge B/(3-2B)\ge B/3+2B^2/9$. The weighted count of Section 35 gives the second inequality in the theorem since $2(311/557)-1=65/557$. No step divides by $B$.

For the rank-nine assertion put $\alpha=311/557$. The bound at $\tau\le\alpha$ follows from Sections 16 and 28 by monotonicity. Otherwise put $\gamma=\tau-\alpha$. The allocation of Sections 42 and 44 uses

$$
0<\gamma\le\frac{41}{3342}<\frac1{81},\qquad
36\gamma\le1-\alpha,\qquad
A_{ij}=3-V_\alpha\ge\frac{140}{5013}B_{ij}^2\ge\frac{B_{ij}^2}{36}
$$

for the corresponding pair in each frame. The single-leg argument applies to the same positive semidefinite form because every nonzero wedge obtained by varying one leg is simple after normalization. The stabilizer estimate of Section 18 gives $A\ge(1-\alpha)B$ on a stabilizer leg. Thus $h=557/246<227/100$ in the distance estimate of Section 44. The two multipliers $81$ and $9$ still give squared distance coefficients below $27/2$ and $18$, respectively. The rank-three cutoff still applies since $27\gamma<15/40$. At the upper endpoint the direct allowance can be exhausted. The charge against the commutation deficit remains strict since $1156(7/4)\gamma<25$, leaving the positive reserve used for the equality argument. This proves the stated orbit assertion, including ties.

## Sources and division of credit

The problem is [Open Quantum Problems E27](https://openquantumproblems.com/p/E27). The diagonal reduction, stabilizer subspace, occupation and compression framework come from [Piotr Sierant, Spectral geometry of nonlocal stabilizer entropy](https://arxiv.org/abs/2609.13106v2). The two-probe and rounding methods are due to [Heming Xiao, rank seven, revision 04896ee](https://github.com/heming-xiao/rank-seven-stabilizer-entropy/tree/04896eee2c449fdaa7e0fa98652afdd1f47dfd18). The determinant correction on two three-qubit registers appears in [Daegeon Kang's proof](https://github.com/d3741141-arch/e27-stabilizer-entropy).

Sections 4 through 10 reconstruct the all-register proof of [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/tree/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight). Section 2 supplies a separate trace verification. Section 10 retains a positive commutation defect. Sections 11 through 45 give additional deductions. The support argument is included in full to make the rank-nine comparison independent of other entries. The attribution of a proof to a public preprint is distinct from journal certification. No priority assertion is made for equivalent formulations.
