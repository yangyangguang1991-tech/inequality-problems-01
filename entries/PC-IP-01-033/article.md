# Pauli symmetries of reduced states

Yang-Guang Yang

## Question

Which symmetries of a reduced state enforce the sorted fourth-moment comparison?

## Result and approach

Suppose each reduced density matrix commutes with a Pauli string with positive rank in both eigenspaces. For rank eight the split may differ on the two sides. At rank nine the block proof treats both ranks at least two. The final argument includes the one-dimensional split and a bound from the marginal commutator norms.
A Clifford change of coordinates turns the symmetry into a block label. Commuting Pauli terms stay within the blocks whereas anticommuting terms connect them. The proof preserves the complex phases until the block estimates can be combined. Synchronized sign products yield a quadratic estimate in the commutator error at fixed spectral gap. The estimate for nearly split spectra permits a minority of opposite sign products, with a loss controlled by their total squared amplitude.

## Scope and attribution

The symmetry is imposed on the actual reduced matrix of the competitor. Existence of a symmetric member of the orbit alone is insufficient.

## A dimension-free comparison along arcs

For a unit vector $\psi$ on a qubit register of dimension $d$, write $a_P=\langle\psi,P\psi\rangle$ for Hermitian Pauli strings and $F_\alpha=d^{-1}\sum_P|a_P|^{2\alpha}$ for real $\alpha>1$. Then

$$
\left|\arcsin\sqrt{F_\alpha(\psi)}-\arcsin\sqrt{F_\alpha(\phi)}\right|
\le \sqrt2\,\alpha\arccos|\langle\psi,\phi\rangle|.
$$

**Proof.** Align the global phase and follow the unit-speed great circle between the two vectors. Its tangent is complex-orthogonal to the state. Apply Pauli orthogonality to the pure density matrix and its derivative. With normalized summation $E=d^{-1}\sum_P$ this gives $E a^2=1$, $E a a'=0$, $E(a')^2=2$. Put $F=F_\alpha$. Removing a multiple of $a$ before Cauchy–Schwarz gives

$$
|F'|=2\alpha |E[(a|a|^{2\alpha-2}-Fa)a']|
\le 2\alpha\sqrt{2(E|a|^{4\alpha-2}-F^2)}
\le 2\alpha\sqrt{2F(1-F)} .
$$

Integrate the derivative of $\arcsin\sqrt F$. To include the endpoints one may first integrate with denominator $2\sqrt{(F+\epsilon)(1-F+\epsilon)}$, then use dominated convergence for the primitive on $[0,1]$. Since the derivative of squared sine has modulus at most one, the same bound holds for differences of the moments.

### A commutator test for nearly split simple spectra

Assume distinct positive squared Schmidt amplitudes at rank eight or nine. Let $g$ be the minimum gap between distinct numbers in this list augmented by zero. On each side $j$ choose a Pauli $P_j$ and write $\epsilon_j=\|[P_j,\rho_j]\|_F$ for the reduced density matrix $\rho_j$. Pinch by replacing it with $(\rho_j+P_j\rho_j P_j)/2$. Choose an ordered eigenbasis in the Pauli eigenspaces, including choices inside ties. Assume the first eight labels occupy both signs at rank eight, or the first nine occupy each sign at least twice at rank nine, separately on each side.

In that basis restore the original ordered eigenvalues to obtain $\sigma_j$. Of all matrices with the original spectrum this one is nearest to the pinching in Frobenius norm, by the trace rearrangement inequality. Thus $\|\sigma_j-\rho_j\|_F\le\epsilon_j$ by comparing to $\rho_j$ and using the triangle inequality. For the corresponding unit eigenvectors $u_i,v_i$ of positive eigenvalues, expand $(\rho_j-\sigma_j)v_i$ in the original eigenbasis. Its squared norm is at least $g^2(1-|\langle u_i,v_i\rangle|^2)$. Align phases so the squared vector distances are at most twice the terms in parentheses. Summing gives a bound $2\epsilon_j^2/g^2$ for the sum of these distances squared.

Use both restored frames with the original Schmidt amplitudes, obtaining a competitor $\phi$ to which Theorem 29.1 applies. Replacing one frame at a time bounds its vector distance from $\psi$ by $\sqrt2(\epsilon_A+\epsilon_B)/g$. Projective angle is at most $\pi/2$ times this distance. The fourth-moment excess over the sorted value is therefore at most $2\pi(\epsilon_A+\epsilon_B)/g$. This controls near symmetry without assuming the original eigenvectors are exactly block supported.

## A quadratic error for synchronized signs

Keep the hypotheses of the commutator test. Suppose in addition that the two prescribed signs on the $i$th paired eigenvectors have a product independent of $i$. Put $e=2(\epsilon_A^2+\epsilon_B^2)/g^2$. The fourth-moment excess is at most $20e$. Thus the comparison has a quadratic error as the commutators tend to zero at fixed gap.

**Proof.** Work with $e<1/20$, since the moment is at most one. In each original Schmidt frame project every vector to its prescribed sign. Write its correct and discarded columns as the matrices $C_j,D_j$, respectively. The squared Frobenius error $e_j=\|D_j\|_F^2$ is at most $2\epsilon_j^2/g^2$ by the aligned vector estimate above. For either sign separately, the Gram matrix of the correct columns is identity minus the Gram matrix of their discarded parts. Its eigenvalues lie in $[1-e_j,1]$. Replace the correct columns by their polar isometry within that sign. The squared singular value losses sum to at most $e_j$, so the Frobenius distance from the correct columns to the orthonormalized columns, summed in squares over both signs and then square rooted, is at most $e_j$. Indeed $1-\sqrt{1-t}\le t$ and the sum of squares is bounded by the square of the sum.

Let $\phi$ be the state in these new frames with the original amplitudes. Theorem 29.1 applies. Project $\psi$ onto the common product sign of $P_A\otimes P_B$ and call the result $x$. In expanding the two frames the single-error terms vanish under this projection. The double-error term has norm at most $\sqrt{e_A e_B}$ by the matrix product bound for the Frobenius norm, and the two correct-frame replacements cost at most $e_A+e_B$. Thus $\|x-\phi\|\le3e/2$ and $\delta=1-\|x\|^2\le3e$.

On the unit ball the fourth moment is Lipschitz with constant eight. Differentiate the product of four expectations and bound each of the eight terms by Hölder, using $d^{-1}\sum_P|\langle u,Pv\rangle|^4\le\|u\|^4\|v\|^4$ from Pauli orthogonality. Hence $F_2(x)\le F_2(\phi)+12e$. For completeness, the leakage from this single Pauli eigenspace costs at most $14\delta^2$. Conjugate the signed Pauli to $Z$ on the first qubit by a Clifford and write the other two vector components as $u,v$ with squared norms $A=1-\delta,\delta$. For each remaining Pauli the identity and $Z$ contributions average to $a^4+6a^2b^2+b^4$ for component expectations $a,b$. The $X,Y$ contributions average to at most $8|\langle u,Pv\rangle|^4$. Summing bounds the increase by $14A^2\delta^2+\delta^4\le14\delta^2$. Combining gives $12e+126e^2\le20e$.

## A bound for imperfect sign agreement

Keep the hypotheses of the commutator test, without requiring a constant sign product. Group the paired labels by that product. Let $\tau\le1/2$ be the sum of squared amplitudes in the lighter group, and keep $e$ as above. The excess of the original fourth moment over the sorted moment is at most
$$
200e+100\sqrt{\tau e}.
$$
This interpolates between a quadratic error for synchronized signs and a linear error in the commutator norm when the minority weight stays positive.

**Proof.** We may assume $e<1/20$. Use the same polar correction within each sign. It preserves the prescribed ranks separately on each side. Hence the corrected state $\phi$ still satisfies Theorem 29.1. Write the original coefficient matrix as $(C_A+D_A)\Lambda(C_B+D_B)^\top$ with diagonal amplitude matrix $\Lambda$. The two correct-column matrices have operator norm at most one, by their separate sign blocks. Decompose $\psi-\phi$ into the two single-error terms and a remainder comprising the double error and polar correction. As above this remainder has norm at most $3e/2$. The full single-error sum has norm at most $\sqrt{2e}$ by the Frobenius product bound. Its restriction to minority labels has norm at most $\sqrt{2\tau e}$ by using the restricted diagonal matrix of operator norm at most $\sqrt\tau$.

Let $\phi_0$ be the restriction of $\phi$ to majority labels, with no renormalization. It is fixed by the product Pauli multiplied by its majority sign, and the majority single-error vector is negated by that involution. The differential of the fourth moment at $\phi_0$ vanishes on this vector by Pauli invariance. On the unit ball the differential has norm at most eight and is Lipschitz with constant 56. Indeed two differentiations of the product of eight vector positions give at most $8\cdot7$ terms, each bounded by the product of the vector norms by the same Hölder estimate as above. Work throughout over the real underlying vector space.

Since $\|\phi-\phi_0\|=\sqrt\tau$, Taylor expansion at $\phi$ therefore bounds the excess by
$$
56\sqrt{2\tau e}+8\sqrt{2\tau e}+12e+
28(\sqrt{2e}+3e/2)^2 .
$$
This is at most the displayed bound for $e<1/20$. For larger errors the claim follows from the unit upper bound on the moment.

## A commutator estimate independent of spectral gaps

**Theorem.** Keep the rank and the prescribed sign counts for the two ordered pinched eigenbases in the commutator test. Allow arbitrary multiplicities among the Schmidt weights and arbitrary pairings of the signs. Put $\epsilon=\epsilon_A+\epsilon_B$. The excess of the fourth moment over the sorted value is at most
$$
70\pi\,\epsilon^{1/3}.
$$
In particular the bound is uniform as positive eigenvalues merge or tend to zero. The exponent and constant are only upper estimates.

**Proof.** If $\epsilon=0$, the reduced states already have the required symmetry and the sign counts give the required support ranks. For $\epsilon\ge1$ use the unit bound. Otherwise put $h=\epsilon^{2/3}$, and sort the $r\le9$ positive weights together with zero. Make consecutive clusters, cutting at every gap strictly greater than $h$. Each cluster has diameter at most $rh$. The cluster containing zero will be treated separately.

As in the earlier argument, restore the original ordered eigenvalues in the pinched bases to get $\sigma_j$, at Frobenius distance at most $\epsilon_j$ from $\rho_j$. The trace rearrangement argument allows ties. On each side use complete eigenbases $u_i,v_k$ for these two matrices in that order, with common eigenvalue list $\lambda_i$ padded by zeros. The original positive frames are paired Schmidt frames. Expanding the squared norm gives
$$
\sum_{i,k}(\lambda_i-\lambda_k)^2|\langle u_i,v_k\rangle|^2
=\|\rho_j-\sigma_j\|_F^2 .
$$
For every cluster away from zero project the original columns into the corresponding restored subspace. The total squared projection error is at most $\epsilon_j^2/h^2$. Within each such subspace take the nearest orthonormal frame to the projected columns. If the singular values of the projection of a frame are $s_i$, the squared distance of the resulting frame from the original one is $2\sum(1-s_i)\le2\sum(1-s_i^2)$ by polar decomposition, with any orthogonal completion on a null space. Thus across these clusters the sum of squared frame distances is at most $2\epsilon_j^2/h^2$. The frames on the two sides may be rotated independently.

Replace the positive weights within each cluster by their mean, including only positive indices in the cluster of zero. Let the new amplitudes be their square roots. The change in amplitude norm is at most $r\sqrt h$ since $(\sqrt x-\sqrt y)^2\le|x-y|$. In the new state use the corrected frames away from zero. For the positive indices grouped with zero use the prescribed pinched basis vectors themselves. Their total weight is at most $r^2h$. Replacing this entire part of the vector costs at most $2r\sqrt h$. Changing the other frames one side at a time costs at most $\sqrt2\,\epsilon/h$, by orthogonality on the other side. The total distance from the original competitor is at most $3r\sqrt h+\sqrt2\,\epsilon/h$.

The new reductions are scalar on each selected cluster subspace. These subspaces are sums of Pauli eigenspaces restricted to the selected basis vectors. Hence both reductions commute with the prescribed Paulis and the rank counts are unchanged. The exact comparison of Theorem 29.1 applies with the new amplitudes. Its sorted state is within $r\sqrt h$ of the original sorted state. Along either change the fourth moment varies by at most $\pi\sqrt2$ times vector distance by the arc estimate. Summing gives the displayed bound since $\sqrt2(4r+\sqrt2)<70$. No individual eigenvector has to be tracked across a vanishing gap.

## A square-root estimate with merging weights

Under exactly the preceding sign-count hypotheses the excess is at most
$$
35\pi\sqrt{\epsilon}.
$$
The estimate is uniform in the register dimensions. The square root comes from clustering the amplitudes and measuring the change of each frame with its Schmidt weights.

**Proof.** The cases $\epsilon=0$ and $\epsilon\ge1$ follow as before. Put $h=\sqrt{\epsilon}/9$ and repeat the clustering with $\sqrt{\lambda_i}$ in place of $\lambda_i$. For indices in different clusters,
$$
(\lambda_i-\lambda_k)^2
\ge h^2(\sqrt{\lambda_i}+\sqrt{\lambda_k})^2\ge h^2\lambda_i .
$$
On side $j$, let $P$ denote the projection onto a restored cluster space away from zero and let $U$ have as columns the original vectors of this cluster. In the polar decomposition $PU=V G^{1/2}$ with $G=U^*PU$, complete $V$ isometrically in the restored space if necessary. Then $U^*V=G^{1/2}$ even on the null space, since $V$ has range in the restored cluster space and $V^*PU=G^{1/2}$. Thus for the diagonal matrix $\Lambda$ of the original weights in this cluster,
$$
\|(U-V)\Lambda^{1/2}\|_F^2
=2\operatorname{tr}\Lambda(I-G^{1/2})
\le2\operatorname{tr}\Lambda(I-G).
$$
No commutativity of $\Lambda$ with $G$ is needed. Summing over the clusters and using the squared-distance identity above bounds the total by $2\epsilon_j^2/h^2$. With the original amplitudes change the frames on the two sides in succession. The other side remains orthonormal at each step, so the combined cost in vector norm is at most $\sqrt2\,\epsilon/h$.

The zero cluster has positive amplitudes at most $rh$. Moving the corresponding columns to the prescribed basis on both sides costs at most $2r^{3/2}h$ in vector norm by the triangle inequality. Finally equalize positive weights within every cluster, keeping the sum of the weights fixed in each. Each new amplitude lies between the old extremes, and the change in the amplitude list is at most $r^{3/2}h$ in Euclidean norm. This last cost also bounds the change of the sorted reference. Apply the same exact commuting comparison to these frames and averaged weights. The resulting excess is at most
$$
\pi\sqrt2\,(4r^{3/2}h+\sqrt2\,\epsilon/h)
\le\pi(12\sqrt2+18)\sqrt\epsilon<35\pi\sqrt\epsilon.
$$
This argument permits independent changes in the two frames within each cluster. It requires no synchronized sign choice.

## An adaptive estimate using individual spectral gaps

The excess under the same sign-count hypotheses is bounded by $23\pi\sqrt\epsilon$. More precisely the bound below can be minimized over partitions of the ordered list of distinct amplitudes into consecutive clusters, including zero in the list. A cluster may be the whole list. Tied amplitudes are never separated.

For each positive index outside the zero cluster let $P_{ij}$ be the orthogonal projection onto its restored cluster on side $j$, and $u_{ij}$ its original unit vector. Let $m_0$ be the total weight in the zero cluster. Let $B$ be the Euclidean change in the amplitude list when positive weights in each cluster are averaged as above. Put
$$
L_j^2=\sum_{i\ {\rm outside\ the\ zero\ cluster}}
\lambda_i\|(I-P_{ij})u_{ij}\|^2.
$$
Then the excess is bounded by
$$
\pi\sqrt2\big(\sqrt2(L_A+L_B)+\sqrt{2m_0}+2B\big).
$$
If only the weights and the two perturbation norms are known, one can use $L_j\le\epsilon_j\max_i\sqrt{\lambda_i}/g_i$ over these indices, with $g_i$ the least distance in weight from $\lambda_i$ to a weight outside its cluster. Use zero for an empty maximum. This follows by retaining just the indicated cross-cluster terms in the squared-distance identity.

**Proof.** On the clusters away from zero apply the weighted polar estimate separately on the two sides, changing the corresponding part of the joint vector by at most $\sqrt2(L_A+L_B)$. In the zero cluster use the prescribed restored columns with the original weights. Choose their phases so that the inner product of the old and new parts on this cluster is nonnegative. This is allowed because the symmetry comparison only fixes the two reduced states. Both parts have squared norm $m_0$, so the change costs at most $\sqrt{2m_0}$. The triangle inequality applies to these differences even though an intermediate sum need not be a Schmidt decomposition. The restored frames together are orthonormal on each side. Changing the amplitudes and changing the reference each cost $B$. Apply the same moment continuity bound as above.

For the uniform constant use the cut rule with amplitude gap $h=\sqrt\epsilon/6$ when $\epsilon>0$. Then $L_j\le\epsilon_j/h$ and $m_0\le h^2\sum_{k=1}^9 k^2=285h^2$. In a cluster of $l$ positive entries let $a$ and $b$ denote their arithmetic and quadratic means in amplitude. Its contribution to $B^2$ is $2lb(b-a)\le2l(b^2-a^2)$. The variance is at most $(l^2-1)h^2/12$, by the pairwise variance formula and the distance bound $|i-k|h$ within the cluster. Summing gives $B^2\le120h^2$ since the total rank is at most nine. Thus $\sqrt{2m_0}+2B<46h$. Finally $\sqrt2(6\sqrt2+46/6)<23$. The exact commuting case handles $\epsilon=0$.

## A two-thirds power under synchronization after clustering

A sign test on subspaces can replace a lower bound on all the positive spectral gaps. Let $\ell>0$ be the smallest positive squared amplitude, $r=8$ or $9$ the rank and $\epsilon=\epsilon_A+\epsilon_B$. Cluster the positive squared amplitudes at any gap threshold $0<h<\ell$, cutting wherever the gap is strictly greater than $h$. Use the restored spectral subspaces on both sides, with the same rank and sign counts as in the preceding test. Assume the following condition only at the chosen scale.

In each cluster, let $U_A,U_B$ be the paired original frames. On the respective sides choose the polar isometries $V_A,V_B$ of their projections into the restored cluster spaces, as above. Write $S_j=V_j^*P_jV_j$ for the sign operators in these coordinate spaces. Require, for one common $\xi\in\{1,-1\}$,
$$
S_B=\xi\,\overline{S_A}
$$
in every cluster. At a singular polar factor existence of such completions suffices. The bar is entrywise conjugation in the paired Schmidt coordinates. No separation of two distinct weights in a single cluster is required.

Then the excess is at most
$$
8 r^{3/2} h/\sqrt{\ell}+40\epsilon^2/h^2.
$$
In particular $h=\epsilon^{2/3}<\ell$ gives the stated power for fixed positive lower weight when the sign test holds at this scale. Arbitrary relative sign rotations are outside this assertion.

**Proof.** Equalize the squared amplitudes to their mean in each cluster. The change in each amplitude is bounded by $rh/(2\sqrt{\ell})$ by the difference of squares. The change of the state and of the sorted reference therefore costs at most $8r^{3/2}h/\sqrt\ell$ in their moment difference, by the unit-ball Lipschitz inequality above.

Diagonalize $S_A$ by a unitary $W$ in each cluster. Rotate both original and both polar frames on the first side by $W$ and on the second by its complex conjugate. The equalized state is unchanged since $W(\overline W)^\top=I$. The rotated polar columns have individual signs whose paired products equal $\xi$, since each restored subspace is invariant. The total squared distance of original to polar columns is at most $2(\epsilon_A^2+\epsilon_B^2)/h^2$ by the cross-cluster sum and polar bound, including the padded zero eigenspaces in that sum. Rotation preserves this cost. Projection of each rotated original column onto the indicated sign therefore discards squared norm totaling at most this same quantity.

Use the proof of the synchronized quadratic estimate with that last quantity in place of $e$. Its small-error part uses only the discarded squared norms, the common product sign and the preserved ranks on each side. Equal weights inside a cluster do not alter these counts. When the quantity is at least $1/20$, the bound by twenty times the quantity is automatic. This gives the second term and proves the claim. The hypothesis is invariant under simultaneous changes of paired coordinates within exact ties when the polar completions are transported with them.

## An estimate for approximate synchronization

In the cluster argument define
$$
\omega^2=\min_{\xi=\pm1}
\sum_{\rm clusters}\|S_B-\xi\overline{S_A}\|_F^2
$$
for the chosen polar completions. The same estimates on ranks and sign counts give a bound on the excess of
$$
8r^{3/2}h/\sqrt\ell+
20\left(\sqrt2\,\epsilon/h+\omega/2\right)^2 .
$$
In particular an error $\omega=O(\epsilon^{1/3})$ permits the two-thirds exponent when $h=\epsilon^{2/3}<\ell$. Exact synchronization is unnecessary.

**Proof.** Take the minimizing common sign. If the squared quantity in parentheses is at least $1/20$ the bound is automatic. Otherwise $\omega<2$. In each cluster the two Hermitian involutions $S_B$ and $\xi\overline{S_A}$ must have the same positive multiplicity. A difference in multiplicities would give a unit vector in the positive subspace of one and the negative subspace of the other, forcing norm difference at least two. Thus the desired signs preserve the prescribed counts.

After equalization and the conjugate rotations of the preceding proof, assign signs using the diagonalized first involution and the common product sign. On the first side the rotated polar columns have exactly the desired signs. On the second side their total wrong-sign squared norm is $\omega^2/4$, by applying the projections $(I-\sigma P_B)/2$ column by column with the prescribed signs $\sigma$. This uses invariance of the restored cluster space. The concatenated frame distance from the original rotated columns to these polar columns is at most $\sqrt2\,\epsilon/h$. Projecting onto the unwanted signs and using the triangle inequality gives the displayed squared quantity as the new discarded mass. The synchronized quadratic argument now applies to those assigned signs. The cost of equalizing the weights is unchanged.

## Choosing both sign bases together

There is a sharp expression for the minimum discarded polar mass before charging the rotation from the original frames. In each cluster set $S=S_A$, $T=\xi\overline{S_B}$ with the same common sign $\xi$ as above. Let $\lambda_j$ run over the eigenvalues of $(S-T)^2$ in all clusters, with multiplicities. Put
$$
e_*=\sum_j(1-\sqrt{1-\lambda_j/4}).
$$
The preceding bound on the excess holds with $\sqrt{e_*}$ in place of $\omega/2$. If $\omega<2$, then
$$
e_*\le\frac{\omega^2}{4(1+\sqrt{1-\omega^2/4})}.
$$
Thus for small mismatch the sign contribution alone has at most half the previous leading squared cost.

**Proof.** Within each equalized cluster choose an orthonormal basis $u_j$ and signs $\sigma_j$ on side one and the conjugate basis with signs $\xi\sigma_j$ on side two. The two wrong-sign squared norms for a column add to
$$
1-\sigma_j\langle u_j,(S+T)u_j\rangle/2 .
$$
The sum of the absolute diagonal entries of a Hermitian matrix is at most its trace norm by spectral decomposition, with equality in an eigenbasis. Thus the minimum without prescribed counts is the cluster dimension minus half the trace norm of $S+T$. Since $(S+T)^2=4I-(S-T)^2$, summing gives $e_*$. Rationalizing the square roots and using $\sum_j\lambda_j=\omega^2$ gives the stated inequality.

Use the minimizing basis and transport the paired original frames as before. If the squared total bound $(\sqrt2\,\epsilon/h+\sqrt{e_*})^2$ is at least $1/20$, the claimed estimate is automatic. Otherwise $e_*<1$. In each cluster a mismatch between an assigned sign count and the rank of the corresponding sign projection costs at least one unit of discarded mass on that side, by the trace bound for two projections. Hence the assignments have the required counts on both sides. The triangle inequality and synchronized quadratic estimate complete the proof. This argument does not assert that the unconstrained minimum has the correct counts for large mismatch.

## Direct optimization with sign counts

There is a test on the original Schmidt frames requiring neither a polar completion of a cluster nor an a priori commutator estimate. Take rank $r=8$ or $9$ and choose any consecutive partition of the positive amplitudes. Replace each amplitude in a cluster by the quadratic mean there. Write $B$ for the Euclidean distance from the original amplitude vector to this normalized replacement. For chosen local Paulis $P_A,P_B$ and a common sign $\xi$, use the original paired frames to define a Hermitian matrix $H$ on each cluster.
$$
H=U_A^*P_AU_A+\xi\,\overline{U_B^*P_BU_B}.
$$
Collect all their eigenvalues in decreasing order $\lambda_1,\ldots,\lambda_r$, retaining multiplicities. Define
$$
e_\xi=\min_{m_0\le m\le r-m_0}
\left(r+\frac12\sum_{i=1}^r\lambda_i-\sum_{i=1}^m\lambda_i\right),
\qquad
m_0=\begin{cases}1&r=8,\\2&r=9.\end{cases}
$$
The minimum is over integers. The excess over the sorted fourth moment is at most
$$
16B+20\min_{\xi=\pm1} e_\xi .
$$
One may minimize this expression over the partitions, paired Schmidt frames and local Paulis. The sign cost is exact for conjugate rotations within the chosen clusters.

**Proof.** Equalization preserves the norm and the ordering of the amplitudes. It costs at most $8B$ for the moment of the state and the same for the sorted reference by the preceding Lipschitz estimate. Conjugate rotations in each cluster now leave the state unchanged. A rotated column indexed by a unit vector $u$ in the cluster and assigned signs $\sigma,\xi\sigma$ loses total squared norm $1-\sigma\langle u,Hu\rangle/2$ when projecting the two original columns. For $m$ positive first signs, the second positive count is $m$ or $r-m$. Both count restrictions are therefore precisely the displayed interval.

The sum of the diagonal entries selected for the first positive signs is bounded by the sum of the largest $m$ eigenvalues of the direct sum. In an eigenbasis the selection weights lie in $[0,1]$ and sum to $m$. The bound is attained by diagonalizing each cluster separately and assigning positive signs to the largest $m$ eigenvalues across clusters, breaking ties arbitrarily. This gives the asserted exact discarded mass, even though the compressions need not be involutions. For mass below $1/20$ the synchronized quadratic argument applies directly to the rotated original columns with these counts. The small discarded mass guarantees full column rank after projection within each sign, since the squared operator norm of the discarded part is less than one. For larger mass the unit bound suffices. No assertion of small mass for arbitrary frames is needed.

## Pinching the amplitude matrix instead of merging clusters

For the same ranks, sign counts and common sign $\xi$, form $H$ on the entire positive Schmidt space by the preceding formula and let $D$ be the diagonal matrix of the ordered positive amplitudes, $\|D\|_F=1$. Let $\Pi$ be any orthogonal projection of allowed rank $m$. Set
$$
e=r+\operatorname{tr}(H)/2-\operatorname{tr}(\Pi H),\qquad
y=\|[\Pi,D]\|_F^2 .
$$
Then the excess over the sorted fourth moment is bounded above by
$$
16\sqrt{2-2\sqrt{1-y}}+20e .
$$
This bound has no partition parameter. It charges only the mixing of opposite sign spaces.

**Proof.** Let $D_0=\Pi D\Pi+(I-\Pi)D(I-\Pi)$. It is positive definite and $\|D-D_0\|_F^2=y$, by writing both differences in two blocks. Thus $\|D_0\|_F=\sqrt{1-y}>0$. In the paired frames replace the coefficient matrix by $D_0/\|D_0\|_F$. The state changes in norm by exactly $\sqrt{2-2\sqrt{1-y}}$ since pinching is an orthogonal projection for the Frobenius inner product. The sorted amplitude vector changes by at most this amount by trace rearrangement. These two changes give the first term by the two Lipschitz comparisons.

Diagonalize the replacement within the two blocks, with conjugate changes on the opposite frame. Assign the first positive signs on the range of $\Pi$ and the second signs by $\xi$. The total discarded mass is exactly $e$ by taking the two block traces, independently of the bases chosen there. The preceding synchronized sign estimate gives the second term, with the unit bound covering $e\ge1/20$.

Take in particular the projection onto the largest $m$ eigenvalues of $H$. If $e<1/20$ the sign separation is automatic:
$$
\lambda_m-\lambda_{m+1}\ge4-2e,\qquad
\sqrt y\le\frac{\|[H,D]\|_F}{4-2e}.
$$
Indeed $2e$ is the sum of the nonnegative deficiencies $2-\lambda_i$ on the first block and $2+\lambda_i$ on the second, since $\|H\|_{\rm op}\le2$. Their sum controls the two boundary terms together. In an eigenbasis of $H$ each cross-block entry of the commutator is the corresponding entry of $D$ times an eigenvalue difference at least $4-2e$ in absolute value. This proves the second inequality. The gap used here is a consequence of small discarded sign mass. There is no lower bound on gaps between Schmidt amplitudes.

## Fourth-power loss for exact sign frames

Keep the pinching notation and all rank and sign counts. The excess over the sorted fourth moment is at most
$$
12e+8\sqrt{2ey}+14(\sqrt y+2\sqrt e)^4 .
$$
In particular, if the sign projections are exact, the bound is $14y^2$. The gain comes from leaving the pinched amplitude matrix unnormalized.

### A comparison for the sorted amplitudes

We use [Wang's eighth-root inequality and Nistal's relabeling comparison](https://openquantumproblems.com/p/E27) at order two. Here are direct arguments for the needed forms. On unnormalized vectors set $N(x)=F_2(x)^{1/8}$ using the homogeneous degree-eight formula. With $d$ the full dimension, put $R_x=(xx^*)^{\otimes2}$ and let $\mathcal T$ average conjugation by $P^{\otimes2}$ over the Hermitian Pauli labels. This is an orthogonal projection in Hilbert-Schmidt space since phases cancel in conjugation and labels form a group modulo phases. Consequently
$$
\begin{aligned}
d^{-1}\sum_P|\langle x,Py\rangle|^4
&=d\langle\mathcal T(R_x),\mathcal T(R_y)\rangle\\
&\le N(x)^4 N(y)^4 .
\end{aligned}
$$
Use the triangle inequality for the fourth-power sum on the four terms in $\langle x+y,P(x+y)\rangle$. It gives $N(x+y)^2\le(N(x)+N(y))^2$. Homogeneity and the identity Pauli show that $N$ is a norm.

For paired computational labels, pad the amplitude list $v$ with zeros to the smaller register size. Extra fixed zero qubits have moment one. The fourth moment is
$$
\sum_{x,u_1,u_2,u_3}\ \prod_{\eta\in\{0,1\}^3}
v_{x+\sum_i\eta_i u_i}
$$
over the binary label space. Indeed the displacements on the two sides must agree. Summing their phase characters in the fourth power forces the four starting labels to sum to zero. They then form the ordered parallelogram $x,x+u_1,x+u_2,x+u_1+u_2$ with common displacement $u_3$. The phase sum cancels the ambient normalization.

For any nonzero direction pair the labels differing by that direction. Take representatives with bit zero in the highest changed position, a complementary subspace. Keep each pair mean and replace its half-difference by its absolute value, putting the larger amplitude first. This does not decrease the displayed sum. Indeed fix the four projected labels $x,u_1,u_2,u_3$ in the complement and average over their four free bits. In each factor the signed difference is multiplied by a character of these bits. Each product of characters averages to zero or one. Pair means are nonnegative, so taking absolute values of all differences can only increase the expansion. If any two entries are inverted in binary numerical order use their difference as the direction. Each effective step increases the list lexicographically and only finitely many permutations exist. Thus the sorted list is maximal.

It follows that the sorted moment for the eigenvalues of $D_0$ is at most the original sorted moment. Indeed diagonalize $D_0$ in its two blocks. Its eigenvalues are the diagonal entries of $D$ in that basis, a doubly stochastic mixture of the original amplitudes. Such a matrix is a convex combination of permutation matrices. For completeness its positive support contains a perfect matching by Hall's condition, since the row sums on any subset cannot exceed the number of neighboring columns. Subtract the minimum entry along a matching times its permutation and renormalize the remainder if nonzero. The number of positive entries decreases. Convexity of the norm and the sorting comparison give the conclusion.

### The two parity components

It suffices to work at $e<1/20$, since otherwise $12e+14(2\sqrt e)^4\ge1$. Work in a basis adapted to $\Pi$, with conjugate basis change on the other frame. Here $D$ denotes the transformed matrix and $D_1=D-D_0$ is off the two diagonal blocks, with $\|D_1\|_F=\sqrt y$. Project the columns onto their assigned signs, giving $C_A,C_B$ and remainders $W_A,W_B$. The assigned sign products are $\xi$. Write $e_j=\|W_j\|_F^2$, so $e_A+e_B=e$. The $C_j$ are contractions. Correcting each sign block by its polar isometry gives frames $V_j$ with $\|C_j-V_j\|_F\le e_j$. Indeed within each sign the Gram deficiency is positive of trace equal to its discarded mass, and $1-\sqrt{1-t}\le t$ on $[0,1]$.

The component of sign product $\xi$ is
$$
\begin{aligned}
x_+={}&C_A D_0 C_B^\top+W_A D_0 W_B^\top\\
&+W_A D_1 C_B^\top+C_A D_1 W_B^\top .
\end{aligned}
$$
It differs from $\phi=V_A D_0 V_B^\top$ in norm by at most $e+e/2+\sqrt{2ey}$, bounding the two polar changes, the double error and the two mixed terms respectively. The other component has norm at most $\sqrt y+\sqrt{2e}+e\sqrt y/2\le\sqrt y+2\sqrt e$, by the same expansion with the two blocks exchanged. Diagonalization within the blocks shows that $\phi$ satisfies the sign-count comparison after normalization. By homogeneity its moment is bounded by the sorted moment for $D_0$, hence by that for $D$. Apply the unit-ball Lipschitz constant eight to $x_+$ and $\phi$, and the single-Pauli leakage bound to the fourth power of the other component norm. This proves the estimate.

## An external rank-eight theorem and its scope

The [rank-eight preprint by Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf) states optimality at order two on arbitrary qubit registers for Schmidt rank at most eight. In its notation $p_i=\mu_i^2$, padding the amplitudes to eight, the optimal fourth moment is
$$
7\left(\sum_i p_i^2\right)^2-6\sum_i p_i^4+
168\sum_{I\in\mathcal P}\prod_{i\in I}p_i+
1344\prod_i\mu_i ,
$$
where $\mathcal P$ consists of the fourteen four-subsets of the first eight binary labels with sum zero. This statement includes arbitrary zero padding of the local registers. It subsumes the value comparison for rank eight under additional support or spectral assumptions. It gives neither a general rank-nine theorem nor a comparison at noninteger orders.

The [E27 catalogue](https://openquantumproblems.com/p/E27) distinguishes this AI-written preprint from Kang's two-register result in local dimensions at most eight. The preprint uses Sierant's sector and occupation bounds and Xiao's two-probe method. Its Sections 3 and 4–16 address different inequalities. The determinant correction alone is insufficient because the weighted plane term may have a positive excess. The companion Rank-Eight-Proof.pdf reconstructs the complete value argument and gives a separate proof of the equality orbit. The restricted comparisons retain their own hypotheses.

## Consequences of the unrestricted rank-eight comparison

The support comparison at rank eight needs no commuting symmetry on either side. At rank nine the perturbative comparison in the companion allows the two frames to start in arbitrary positions, without an assumed decomposition into sign blocks.

The accompanying [proof and equality cases](Rank-Eight-Proof.md) give a self-contained verification of the order-two theorem of [Saturnboots](https://github.com/Saturnboots/quantum-research-notes/blob/c604ee71155751bda9935ba11f2447eb79ee8b4a/E27-rank-eight/paper.pdf). The file Rank-Eight-Proof.pdf also contains the quantitative comparison, the equality argument and a separate rank-nine result. The rank-nine condition uses amplitudes proportional to a unit eight-vector followed by a positive entry at most $10^{-7}$ times the product of its eight coordinates. General rank nine remains open.

## Independent Pauli splittings and a bound from commutator norms

For the order-two moment the following strengthens the rank-nine result. Throughout this section a nontrivial splitting of a density matrix means a commuting Hermitian Pauli with positive rank on both signs. A scalar action on the support is excluded.

**Theorem.** At rank nine the ordered value is an upper bound if each reduced density has a nontrivial splitting. The two positive ranks may be one and eight. The signs and the ranks on opposite sides need not agree. The bound is attained in the class by the ordered state. Through rank eight no splitting is necessary.

There is also an estimate without sign choices or a spectral gap. For a reduced density $C$ in dimension $D$ write $\epsilon_a=\|[W_a,C]\|_F$ for the entire list of Hermitian Pauli commutator norms, including the identity. For each nonzero label $b$ define
$$
m_b=\left(-\frac1{2D}\sum_a(-1)^{[a,b]}\epsilon_a^2\right)^{1/2},
\qquad
\eta(C)=\min_{b\ne0,\ m_b<1}\frac{\epsilon_b}{1-m_b}.
$$
The bracket in the sign is the binary symplectic form. This is a function of the commutator norms alone. For a rank-nine state $\psi$ with marginals $C_A,C_B$ one has
$$
F(\psi)-F_{\rm CB}
\le 4\,18^{1/4}\left(\sqrt{\eta(C_A)}+\sqrt{\eta(C_B)}\right).
$$
The estimate is uniform in both register sizes. It does not assert that one unqualified small commutator is sufficient. In particular the minimum excludes an unused ancillary bit acting by a scalar. At zero it recovers exactly the hypothesis of the splitting theorem on the corresponding side.

### Reduction to one marginal at a time

For a trace-one positive matrix $C$ write $G(C)$ here for the moment of the unit vector with coefficient matrix $\sqrt C$. Section 1 of the [companion proof](Rank-Eight-Proof.md) gives
$$
F(\psi)\le\frac{G(C_A)+G(C_B)}2 .
$$
Indeed the two fourth tensor sums pair by the trace inner product after transposition. Apply twice the inner product bound by the sum of squared norms. Each squared norm is the moment of the frame paired with its conjugate, hence the value at the specified square root. This works for repeated eigenvalues and different register sizes.

For a commuting split with both ranks at least two apply [the block comparison](proof.md#s251) to that conjugate pair. For the remaining split let $z$ span the one-dimensional part of the support and let $R$ be the other eigenspace within the support. The fourth exterior action of the splitting Pauli is minus the identity on $z\wedge\Lambda^3 R$. The invariant projection therefore vanishes there. Terms with two copies of $z$ vanish identically. This is exactly condition (L) in Section 17 of the companion, also on the conjugate side. Thus $G(C)\le F_{\rm CB}$ for either kind of split. The ordered state has a splitting by the fourth binary coordinate. This proves the exact assertion.

### Detecting a nontrivial action

With $c_b=\operatorname{tr}(W_b C)$, orthogonality and conjugation give
$$
\epsilon_a^2=2\operatorname{tr}C^2-\frac2D\sum_b(-1)^{[a,b]}c_b^2 .
$$
Character orthogonality over all $D^2$ labels yields $m_b=|c_b|$ for $b\ne0$. In particular the square root is real. The smaller of the two sign masses is $(1-m_b)/2$. The minimum exists since two anticommuting Paulis cannot both have deterministic signs in one state. It vanishes precisely when some commuting Pauli has both sign masses positive.

### Restoring the spectrum and taking the square root

Fix a minimizing Pauli $W_b$. In an ordered eigenbasis of $(C+W_b C W_b)/2$ respecting its two signs, restore the original eigenvalues of $C$, including zeros, to obtain $S$. By nearest-point trace rearrangement as in the simple-spectrum test,
$$
\|S-C\|_F\le\epsilon_b,\qquad
\|S-C\|_1\le\sqrt{18}\,\epsilon_b .
$$
Here the second norm is the trace norm. The difference has rank at most eighteen. If all positive eigenvalues of $S$ have the same sign space, the opposite projection gives
$$
(1-m_b)/2\le\|S-C\|_1\le\sqrt{18}\,\epsilon_b .
$$
Then $8\,18^{1/4}\sqrt{\eta(C)}\ge1$, which bounds the single-frame excess trivially.

Otherwise $S$ has a nontrivial splitting and the exact assertion applies to $G(S)$. We include the square-root estimate to keep track of the norm convention. Put $A=\sqrt C$, $B=\sqrt S$ and $E=A-B$. For an orthonormal eigenbasis of $E$ with eigenvalues $e_i$, the diagonal entries of $C-S=AE+EB$ equal $e_i(A_{ii}+B_{ii})$. Their absolute sum dominates $\sum_i e_i^2$, since $A,B$ are positive semidefinite. This proves the Powers-Størmer inequality in the needed case,
$$
\|\sqrt C-\sqrt S\|_F^2\le\|C-S\|_1 .
$$
For two normalized vectors with Pauli expectation lists $a,b$, the fourth moments differ by at most eight times the vector distance. In fact $|a_j^4-b_j^4|\le 2|a_j-b_j|(|a_j|+|b_j|)$. The normalized Euclidean norm of each list is one and that of the difference is the Frobenius distance between the pure densities, at most twice the vector distance. The normalization here divides the sum of squares by the Hilbert dimension. Applying this to the vectorized square roots gives
$$
G(C)-F_{\rm CB}\le8\,18^{1/4}\sqrt{\epsilon_b}
\le8\,18^{1/4}\sqrt{\eta(C)} .
$$
Combining the two independent bounds proves the result. In the earlier setting where the nine restored slots meet both signs on each side one can simply use $\epsilon_b$ on each side, with no divisor. No synchronized ordering of eigenvectors across the two sides occurs in this argument.

## The two smallest amplitudes at rank nine

Sections 15 to 45 of the [companion proof](Rank-Eight-Proof.md) give a stronger sufficient condition independent of the size of the first seven amplitudes. Let $t$ be the ninth amplitude and $\nu_7$ the eighth, in decreasing order. The ordered state maximizes the order-two moment if $3342t^2\le1907\nu_7^2$. Section 45 proves this uniform bound. The same comparison holds at every last ratio when amplitudes two through eight coincide. There is no gap requirement if each support contains an eight-dimensional stabilizer code. In these cases the maximizing states form one local Clifford orbit up to phase. Arbitrary rank nine is unresolved here.

## Scope of the one-dimensional splitting argument

The split with dimensions one and eight proves the ordered upper bound. The positive loss asserted for certain unbalanced splits in Theorem 29.1 applies only to the rows of the table there. Extending that loss to every one-dimensional split at rank nine would be false. The ordered representative itself has such a split and attains the ordered value. In fact for the one-dimensional sector the stronger conclusion of the companion applies if both sides have this property, with no condition on which Schmidt coefficient the isolated vector carries. The argument uses the isolated line as a subspace of the support. It is invariant under a change of eigenbasis within repeated eigenvalues.

There is a convenient direct estimate in the notation of the commutator theorem. Denote by $s$ the smaller of the two sign masses for the chosen Pauli and put $E=\|[C,W_b]\|_F$. If $\sqrt{18}E<s$, the spectrum-restored matrix must retain both signs. The excess for this marginal is then at most $8\,18^{1/4}\sqrt{E}$. If both marginals meet this test one takes the average. Here $s=(1-m_b)/2$ is recoverable from the full list. Alternatively, for a fixed Pauli, continuity of the two off-diagonal blocks gives the same conclusion whenever the displayed test holds.

For clarity, the fourth-power Lipschitz step only needs the inequality
$$
|x^4-y^4|\le 2|x-y|(|x|+|y|),\qquad |x|,|y|\le1 .
$$
Pauli orthogonality gives norm one to the expectation lists in the normalization of the proof. The pure-state density difference has Frobenius norm at most twice the vector difference. This gives the factor eight for one marginal. A bound on a single commutator without a sign-mass requirement would permit an unused ancillary qubit, so no inference about an unrestricted frame follows from such a bound.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
