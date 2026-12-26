# Supporting arguments

PC-IP-01-023 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s108"></a>

## 108. Four-dimensional preparations and two measurements

<a name="s108-01"></a>

### Theorem 88

In a finite prepare-and-measure game without shared entanglement let both receiver settings be implementable by projective measurements, classical randomization and postprocessing on the same four-dimensional space. A perfect quantum strategy implies a deterministic perfect strategy with four messages. Mixed preparations are allowed. Perfection means every output in the support wins on each promised input. Cruzeiro proved simulation in dimension three for arbitrary measurements and gave a separation in dimension five using a nonprojective measurement. See [Theorems 8 and 10 and question (53)](references.md#r168) and the [public formulation](references.md#r169). For the general case see the proof by [Yu](https://doi.org/10.5281/zenodo.25110949) and the formalization report by [Peng](https://aixiv.online/abs/2612.04335).

<a name="s108-02"></a>

### Lemma · A lemma on unitary matrices of order four

For each complex unitary matrix $U$ of order four, there exists a column permutation $\pi$ such that $\det U_{I,\pi(I)}\ne0$ holds for every $I\subseteq\{1,2,3,4\}$. The empty determinant is one. We prove the lemma for complex unitaries by the finite enumeration below.

First, only record the non-zero positions of $U$. Each row and column is non-empty. Two distinct rows or two distinct columns cannot have exactly one common nonzero position, since their inner product would then have exactly one nonzero term. A non-zero determinant ensures at least one non-zero permutation on the diagonal. List all zero-one matrices that satisfy these necessary conditions. Under independent row and column reordering, 16 candidates are obtained. The reordering does not affect the conclusion of the lemma.

By fixing two rows and restricting the four columns to these two rows, four two-dimensional complex vectors are obtained. The zero vector is recorded separately. Only vectors with either the first or second coordinate on a fixed line are supported. Vectors with non-zero coordinates in both coordinates are enumerated according to the "common complex line" relationship. If such columns exist, they cannot all lie on a single line, otherwise the inner product of the two rows would equal a non-zero complex constant multiplied by the sum of a set of strictly positive squared moduli. Two restricted columns form a non-zero two-by-two minor only when both are non-zero and not collinear. The same rules apply to the constraints on columns and rows as well.

The six binary indicators are arranged in the order $12,13,14,23,24,34$. The complement reverses this order. The Jacobi complement identity and $U^{-1}=U^*$ yield complementary second-order submatrix module equality. The second-order exterior power $\bigwedge^2 U$ is also a unitary matrix, and its non-zero entries in the rows and columns must not intersect each other. Based on this, the possible masks for the first three row pairs are enumerated first, the latter three are enforced by the complement, and then the necessary conditions for pairs to be orthogonal with both sides are filtered out. Appendix O, third paragraph: 405 candidate tables are obtained (counted separately for 16 types of first-order tables). Each table is examined for 24 permutations, and there is always one such permutation where both the first-order diagonal and three representative second-order minors are non-zero. The other half of the second-order minors and all third-order minors are satisfied by complements, while the fourth-order minors come from unitary properties. This screening only uses the necessary conditions that all unitary matrices must satisfy. Even if some unimplementable tables are retained, it does not affect the general conclusion.

<a name="s108-03"></a>

### From complementary minors to messages

Let $U_{ij}=\langle e_i,f_j\rangle$ be the transition matrix between two orthonormal bases. The measurement results are arranged into four pairs $(e_i,f_{\pi(i)})$. Any one of each pair can be chosen, and the resulting four vectors always form a basis. Since replacing the element $e$ in the index set $I$ with $f$ results in a determinant that is exactly the minor in the lemma, with at most a sign change. For a non-zero density matrix $\rho$, if the probability of at least one outcome in each pair is zero, a ray falling into $\ker\rho$ can be extracted from each pair, leading to a contradiction. Therefore, a certain pair has a positive probability in both sets of measurements. Just send the number of this pair, so that the receiver can output the corresponding label according to the setting.

General projections can be first subdivided into rank-1 rays, and then the results are combined. If there is stochastic post-processing, a strictly positive output is selected for each ray, and the label retains all possible preparations that the ray may have. If the measurement is a convex combination of several above-mentioned measurements, the failure probability for any commitment input is the weighted sum of the non-negative failure probabilities of each branch. In a perfect strategy, each positive-weight branch is perfect for all commitment inputs in this setting, so each branch can be selected independently. General randomness can also be handled using a finite representation of the convex hull in finite-dimensional and finite-output cases.

<a name="s108-04"></a>

### The necessary and sufficient conditions for two sets of fixed bases

The pairing argument gives an equivalence in every dimension $d$. For fixed orthonormal measurement bases, $d$ classical messages suffice to simulate the support of every finite list of preparations if and only if a column permutation of the transition matrix makes all principal minors nonzero. Sufficiency was proved above. Conversely, suppose that for every permutation $\pi$ some selection of one ray from each pair fails to span the space. Choose a unit vector orthogonal to this selection for each $\pi$. Use these at most $d!$ vectors and both sets of basis states as preparations. Allow exactly the outcomes of positive quantum probability. The basis states force each of the two coordinates of the classical decoder to take all labels. Hence the $d$ messages pair the two lists by a permutation. The vector chosen for that permutation forbids at least one outcome in every pair. This rules out every deterministic decoder and therefore every perfect randomized strategy.

<a name="s112"></a>

## 112. A dual criterion and a finite bound in dimension four

<a name="s112-00"></a>

Let the non-zero directions of two finite-rank POVMs be $A=(a_i)$ and $B=(b_j)$. Let the vector absorption weights be the square root of $\sum_i a_i a_i^*=\sum_j b_j b_j^*=I_d$. Define a set of $d$ label pairs $(i_k,j_k)$ as available pairs, where each time $a_{i_k}$ or $b_{j_k}$ is selected from $k$ pairs, the resulting $d$ vectors form a basis. This is regarding the conditions for $2^d$ determinants. The game merely requires avoiding prohibited outputs. Removing zero elements, decomposing a positive effect spectrum into rank-1 effects, and restoring the labels to the original output all preserve a perfect simulation from fine measurement to the original game. The model in the original paper corresponds to the three-dimensional theorem [R180](references.md#r180).

<a name="s112-01"></a>

### Lemma

For a fixed pair of rank-one measurements every support game with finitely many preparations can be simulated perfectly with $d$ classical messages if and only if an admissible pairing exists. For sufficiency, take any pure state. Unless some pair has positive probability at both ends, one can select a vector orthogonal to the state from each pair. These $d$ vectors cannot span. A successful pair gives a legal answer for each setting. In the mixed state, only one pure state within its support needs to be selected, and the output that can occur in the pure state can also occur in the mixed state.

Conversely, the hyperplanes formed by $A\cup B$’s $d-1$ linearly independent directions are considered, and a normal pure state is assigned to each hyperplane. Each configuration guarantees that only outputs with a strictly positive probability are allowed. This is a finite game. Two columns of decoding labels for any $d$ messages produce $d$ pairs of vectors. If a certain selection is linear, the subspace it spans is supplemented by $A\cup B$ to form the above hyperplanes. The corresponding normal state disables at least one response for each message. Therefore, perfect decoding must have available pairs. Fewer messages can be used, and repeated labels can compensate. This proof is also valid for non-real coefficients. The same argument shows that to simulate all preparations of two fixed sets of rank-1 measurements, at least $d$ messages are required, and at most $d-1$ selected directions from the first set are considered.

<a name="s112-02"></a>

### Four-dimensional reduction

If there exists a two-set four-dimensional separation, then there exist counterexamples where the total number of non-zero elements in the two groups is at most $17$, each group at most $13$, and the preparation number is at most $\binom{17}{3}=680$. In the real number case, this is equivalent to $11,7,165$. The preparation number is a constructive upper bound. Practically, only distinct hyperplanes need to be retained.

Proof. Choose a nonzero positive relation among the original measurement elements with inclusion-minimal support

$$
\sum_{i\in I}\alpha_i a_i a_i^*=\sum_{j\in J}\beta_j b_j b_j^*=S,\qquad \alpha_i,\beta_j>0.
$$

Fix the symbols on both sides. If the real linear kernel of these signed matrices exceeds one dimension, move the kernel vector along the side that is independent of the existing coefficients until the first coefficient becomes zero. The remaining coefficients remain non-negative and will not be all zero, violating the minimality condition. Therefore, the number of elements is at most the real dimension of the symmetric matrix space plus one, i.e., $d^2+1$. The real version is $d(d+1)/2+1$. The positivity also ensures that both sides of the equation form subspaces of $H=\operatorname{ran}S$.

If $r=\dim H<4$, multiplied by $S^{-1/2}$ on $H$ and absorbing positive weights, yields two sets of rank-one POVMs. Clearly, for dimension one, and for dimensions two and three, there are $r$ available pairs as established by the perfect simulation theorem of the original paper and the aforementioned inverse lemma. All vectors of the two original POVM sets are projected onto $H^\perp$, and the zero vector is discarded, resulting in two additional POVM sets with a dimension $4-r$ for pairing. The first set is shifted back to $H$, while the second set is upgraded according to its original labeling. Any cross-section of the combined two sets is first basised in the quotient space, and then basised in $H$, thus forming a basis in four dimensions. This eliminates the low-rank common zero. When $r=4$, the submeasurement retained after whitening has at most 17 elements. Any pairing would lift to the original measurements, so this is itself a counterexample. Each side spans four dimensions and thus requires at least four elements. Apply the normal-state construction. In particular, a common direction gives a rank-one positive relation on one ray, so four messages suffice. See [R181](references.md#r181) for the lower-dimensional results of the original paper.

<a name="s117"></a>

## 117. Complex four-dimensional subspaces and rank-one reflections

<a name="s117-00"></a>

Take a non-zero alternating four-form $\Omega$ on $\mathbb C^6$. For the above two standard reflection bases, there exist four pairs of $(e_{i_k},f_{j_k})$ such that all 16 cross-sections take non-zero values under $\Omega$. In particular, by pulling back any non-zero volume form of a four-dimensional $W$ through $P_W$, a non-zero four-form is obtained. This proves the conclusion in the previous section $d=4$. Here, the claims for all alternating forms are stronger, so the subsequent integer dimensionality reduction does not require the form to be decomposable as assumed.

In the standard quadform basis, the complementary binary index $\{i,j\}$ is used to label 15 coordinates. The linear functionals given by four integer vectors are the corresponding signed quartic minors. The common factors are removed and the sign of the first non-zero term is unified. Appendix P3 selects four different labels from each side and then attempts all $4!$ types of pairings. There are a total of $\binom64^2\,4!=5400$ such combinations. There are 260 non-zero primitive forms and one zero form. Eliminate pairs containing zero-crossing sections, and merge sets of the same form to obtain 3,645 lists. The failed $\Omega$ must eliminate at least one form for each list.

If there are complex counterexamples, fix one disappearing form in each list. The common kernel of these integer rows is non-zero, hence there exist non-zero rational vectors. After reduction, they become primitive integer vectors $p$. They are non-zero modulo any prime number, and each selected form must be the same integer row under both primes. By examining all $2^{15}-1$ non-zero vectors modulo 2, only 1,242 of them satisfy the condition that at least one form disappears in each list. For the synchronization permutation of six coordinates, the symbols vanish modulo 2, so only 18 orbits are required. Any true integer solution can be synchronized to one of these odd/even orbits, and the resulting integer solution remains primitive.

Fix a representative, and keep only the rows in each list where the modulo 2 equals zero at this representative. Then, on $\mathbb F_{101}$, require that at least one row in each remaining list disappears. The candidate vectors modulo 101 can be any non-zero vector, without having to equal any specific enhancement of the parity vector. Appendix P3 exhausts these 18 systems by row-by-row elimination, single-item propagation, and shortest-list branching. After removing the common row space, the proportional rows only require one term to be retained. Every branch reaches full rank. The search visits 405,631 nodes and leaves no nonzero solution. Thus the specified vanishing rows cannot be chosen simultaneously and there is no complex counterexample. Reduction modulo two alone leaves 1,242 candidates. Both reductions must use the same choice of vanishing rows.

<a name="s117-01"></a>

### A directly verifiable comparison family

The two full bases of the first-order alignment reflection $U=I-2vv^*$, where $v^*v=1$. Let $p_i=|v_i|^2$. The zero-weight coordinates on both sides are the same ray and must be paired with themselves. Otherwise, it could appear twice in the same cross-section. Only positive-weight coordinates are considered below. When the two bases are paired as a permutation $\pi$, all cross-sections are independently equivalent to $\det U_{I,\pi(I)}\ne0$ for all subsets $I$. This holds for $I=\pi(I)$ as $1-2\sum_{i\in I}p_i$. If $|I\setminus\pi(I)|=1$, the determinant of the expanded rank-1 perturbation is a non-zero $\pm2v_r\bar v_s$. If this difference set contains at least two terms, then at least two rows are dependent only on a subset of ranks, and the minor is zero.

Therefore, except for the identity permutation, a permutation must have only one non-trivial cycle, and its length must be 2 or 3. Two non-trivial cycles can each select a point to produce a set with size 2, and a cycle of length at least 4 can select two non-adjacent points to produce the same obstacle. Conversely, a single cycle of length 2 or 3 yields a set with size 1 for every non-invariant subset. Thus, a pairing exists if and only if there is no subset with total weight equal to $1/2$, or there exists a pair or triple $C$ that crosses each equally weighted bipartition, that is, both sides of the bipartition are encountered simultaneously. This holds for at most five positive-weight coordinates. For two or three points, take a single cycle for all points, and the identity element for one point. For four points, one coordinate with a weight different from $1/2$ can be left, and the rest form a triangle cycle. For five points, if there is a single point with half the weight, then a triple containing it and the other two points suffices. If no such point exists, a triplet whose total weight is less than half can be chosen, which is always possible since the average weight of all triplets is $3/5$. The complement of the second point is also less than half, and there cannot be equal-weight pairs that do not pass through the triplet. For six equal weights, a group with at most three points can be contained in a half-weighted three-point set. Thus, no six pairs exist, which is consistent with the previous section.

The order-five problem is also equivalent to a boundary case in dimension four. Using a set of standard rank-one projective measurements in four dimensions, and a set of at most five rank-one elements, after complementing zeros, it becomes a $4\times5$ row-isometric matrix, which can be complemented into a $5\times5$ unitary matrix $U$. The four-dimensional pairing yields a permutation $\pi$ for the fifth-order problem, by matching the unused column to the fifth row. The required nonzero minors are those omitting the fifth row, namely $\det U_{I,\pi(I)}$. By Jacobi's complementary minor identity for unitary matrices, the condition involving the fifth row is equivalent to its complement. Thus the pairing property for every unitary of order five is equivalent to the four-message support condition for a basis measurement and a rank-one measurement with at most five effects in dimension four. The above reflection family provides a solved subclass of this equivalence problem. For two arbitrary measurements in dimension four the preliminary reduction to at most 17 effects in total is given in [Section 112](proof.md#s112).

<a name="s124"></a>

## 124. Excluded supports for general measurements in dimension four

<a name="s124-01"></a>

### Corollary · Conclusion

In $\mathbb C^4$, if one set of measurements is a rank-1 projective measurement, and the other set is a POVM with at most five non-zero rank-1 elements, then four classical messages suffice to preserve perfect performance. This also applies to measurements obtained by post-processing these measurements using classical outputs. For a finite mixture in which each branch satisfies the hypothesis, one may fix a branch of positive weight, and a positive probability label can be chosen according to the respective output transition probabilities. An outcome forbidden for the mixed measurement cannot occur in such a refinement.

**Proof.** Take the first measurement to be the standard basis. Absorb the weights into the vectors of the second measurement and append zero columns as necessary to obtain a $4\times5$ matrix with orthonormal rows. Complete it to a unitary matrix by adjoining one row. Apply [Section 123](proof.md#s123) and retain the first four rows and their matched columns. The requisite four-dimensional minors occur among the nonvanishing minors of the completed pairing. A zero effect cannot be matched to any retained row. This proves the claim and gives the pairing in [Section 117](proof.md#s117).

Each four-dimensional rank-1 POVM has at least four non-zero elements. When there are exactly four, they form an orthonormal basis. Therefore, if there is a counterexample to the four-dimensional general problem, after refining both measurements to rank-one effects, the two groups must have at least ten nonzero elements in total. Combined with the minimal positive relation reduction in [Section 112](proof.md#s112), if a possible counterexample exists, there is a representation with a total of 10 to 17 effects, at most 13 in either group and at most 680 configurations. For real frames the corresponding bound is 11 effects. An example of a counterexample may have multiple representations. The upper bound here refers to the selectable minimal representation. With a total of ten, there are two types: $4+6$ and $5+5$. For the full negative answer see Yi Yu, Theorem 1, and [the formalization report by Liuning Peng](https://aixiv.online/abs/2612.04335). This conditional support reduction alone does not prove it. For the Left to Solve statement and verification requirements see [R169](references.md#r169)

<a name="s125"></a>

## 125. An upper bound for rank-one reflections

<a name="s125-00"></a>

Let $m(U)$ represent the costs of two labeled measurements composed of the standard basis and the columns of $U$. For $U_v=I-2vv^*$ and $\|v\|_2=1$, there are

$$
\max_v m(U_v)=
\begin{cases}
d,&1\le d\le5,\\
\lfloor 3d/2\rfloor-1,&d\ge6 .
\end{cases}
$$

The equal modulus axes of even $d\ge6$ reach their maximum value. For odd $d\ge7$, a zero coordinate can be chosen, with the rest having equal modulus. The cost of equal modulus axes in odd dimensions is only $d$, since there is no subset whose total weight is exactly half. The latter assertion follows from the formula for principal minors in [Section 117](proof.md#s117).

Assume first that all $p_i=|v_i|^2>0$, and $d\ge6$. Draw the message $(i,j)$ as a directed edge from $i$ to $j$ with self-cycles allowed. Write $x_i=v_i s_i$ and $\mu=\sum_i p_i s_i$ for a non-zero pure state. The message is successfully processed $s_i\ne0$ and $s_j\ne2\mu$. Take the $t=\lfloor d/2\rfloor+1$ coordinates with the largest weight, whose total weight is at least $t/d>1/2$. At these $t$ points, form a directed cycle. Then add a self-loop to $d-2$ of all points, leaving no self-loop between adjacent points on the cycle. The total number of messages is $t+d-2$.

If $\mu=0$, it must support at least two points. It may either contain a self-loop or include those two adjacent points. In either case, a success message is returned. If $\mu\ne0$, the average value of all $s_i$ divided by $2\mu$ equals $1/2$. If all messages fail, then for each edge, if the starting point is non-zero, the ending point must be 1. Self-loops outside the cycle ensure that all values are either 0 or 1. Once a non-zero value appears on the ring, it propagates along the ring until all values become 1. Otherwise, all values become 0. When the ring weight exceeds half, neither of the two options can yield the mean value $1/2$. This proof also applies to complex amplitudes. For a mixed state, a vector can be chosen from the support.

If there are only $r$ positive-weight coordinates, assign a self-loop to each of the $d-r$ zero-weight coordinates. The positive-weight blocks are processed according to the upper method or low-dimensional results. The cost for $r\ge6$ is at most $d-r+\lfloor 3r/2\rfloor-1=d+\lfloor r/2\rfloor-1$. For $r\le5$, it is at most $d$. The minimum universal cost for rank-1 fine measurement itself is at least the dimensionality, as described in [Section 112](proof.md#s112). More generally, for complex reflections $I+(\zeta-1)vv^*$, $|\zeta|=1$, and $\zeta\ne-1$, each leading minor under the identity permutation is $1+(\zeta-1)\sum_{i\in I}p_i$. The segment $[1,\zeta]$ avoids zero, so the cost of these unitary matrices is all equal to $d$.

<a name="s123"></a>

## 123. Paired principal minors of a unitary of order five

<a name="s123-01"></a>

### Theorem · Unitary matrices of order five

For any $U\in U(5)$, there exists a permutation $\pi$ such that all $\det U_{I,\pi(I)}$ are non-zero. Yi Yu reports this statement in the projective-case note listed as reference 4 in his ququart paper. The following reduction and the included P045.js verifier give a computer-assisted proof for arbitrary complex entries, including exact cancellations.

By Jacobi's complementary minor identity,

$$
\det U_{I,J}=(-1)^{\sum I+\sum J}\det U\,\overline{\det U_{I^c,J^c}}.
$$

It suffices to check minors of orders one and two after pairing. Encode the support of each row by a nonempty five-bit mask. The supports of two rows cannot meet in exactly one column, by orthogonality. The same restriction holds for column supports. The determinant expansion must also contain a nonzero product. Enumerate nondecreasing lists of five row masks. For each retained list identify its images under all $5!$ column permutations, sorting the rows again after each permutation. The three necessary conditions leave 96 classes. Some need not be realizable. Every unitary support is included up to independent permutations of the rows and columns.

In each class the 100 Boolean variables $m_{I,J}$ record the nonvanishing of the two-by-two minors. The support fixes the order-one variables. Use complementary minors for orders three and four. The following conditions are necessary.

- In the two-by-two determinant expansion consider both products, one on each diagonal. If both vanish, the determinant vanishes. If exactly one is nonzero, the determinant is nonzero. If both are nonzero, cancellation is possible. On three columns common to the two row supports, vanishing of a minor is equivalent to proportionality of its two column vectors. Transitivity of proportionality rules out exactly one nonzero minor among the three.

- Whenever two rows overlap, at least one two-by-two minor on their common columns is nonzero. Otherwise one row restricted to the overlap would be a fixed nonzero multiple of the other there. Their Hermitian inner product would be that multiple or its conjugate times a strictly positive sum of squares. Apply both rules also to the transpose.

- Expand each minor of order three or four along each row and column. On moving the determinant to the same side as the Laplace terms, exactly one nonzero term is impossible. For the two dense support classes with at least 24 nonzero entries also impose the Desnanot-Jacobi identity for each minor of order three. For pivot $(i,j)$ let the other rows be $a,b$, the other columns $c,d$, and write $M_{st}=\det U_{\{i,s\},\{j,t\}}$. The three products $u_{ij}\det U_{I,J}, M_{ac}M_{bd}, M_{ad}M_{bc}$ sum to zero with appropriate signs. A single nonzero product is therefore impossible. This condition still applies at a zero pivot.

- For a counterexample every permutation $\pi$ supported on nonzero entries must admit a two-element set $I$ with $m_{I,\pi(I)}=0$. Other permutations already fail at order one.

The program P045.js (Q1) encodes these conditions as clauses. To exclude a unique nonzero product, select each possible such product in turn and distribute the disjunction that either the product vanishes or a different term is nonzero into conjunctive normal form. Propagate unit clauses, then branch on both values of an unassigned variable until an empty clause appears or every clause is satisfied. Branching order affects only the search cost. All 96 classes are unsatisfiable under the counterexample assumption. The search visits 21,728 nodes, with 11,739 in the largest class. Since the model is a superset of the vanishing patterns of complex unitaries, exhausting it suffices. A separate Grassmann–Plücker support model and SAT solver gave the same exclusion. The argument here uses Q1 alone.

Yi Yu is credited with the negative answer for general measurements. Liuning Peng reports a Lean 4 formalization. Assuming the frame theorem, an error below an absolute constant divided by the outcome count already implies perfect classical feasibility.