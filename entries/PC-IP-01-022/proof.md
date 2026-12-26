# Supporting arguments

PC-IP-01-022 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s108"></a>

## 108. Four-dimensional preparations and two measurements

<a name="s108-01"></a>

### Theorem 88

In a finite prepare-and-measure game without shared entanglement let both receiver settings be implementable by projective measurements, classical randomization and postprocessing on the same four-dimensional space. A perfect quantum strategy implies a deterministic perfect strategy with four messages. Mixed preparations are allowed. Perfection means every output in the support wins on each promised input. Cruzeiro proved simulation in dimension three for arbitrary measurements and gave a separation in dimension five using a nonprojective measurement. See [Theorems 8 and 10 and question (53)](references.md#r168) and the [public formulation](references.md#r169). The general four-dimensional case is covered separately by [Yu](https://doi.org/10.5281/zenodo.25110949) and [Peng](https://aixiv.online/abs/2612.04335).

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

<a name="s109"></a>

## 109. A six-dimensional separation and its message cost

<a name="s109-01"></a>

### Theorem 89

There is a game with 35 preparations, two projective settings and six outcomes per setting that has a perfect strategy in dimension six and requires exactly eight classical messages. For $d=6k+r$ with $k\ge1$ and $0\le r<6$, two projective settings in dimension $d$ can give an exact classical cost of $8k+r$. The construction follows Cruzeiro's five-dimensional design, using difference vectors, equal-weight three-term vectors and measurements obtained by compressing reflections. See equations (41)–(51) in [R168](references.md#r168).

In $\mathbb R^6$, take the standard basis and each column of $H=J/3-I$, and $J$ is a full-ones matrix. $H^tH=I$. These are prepared as all 15 $(e_i-e_j)/\sqrt2$ and all 20 $\mathbf1_T/\sqrt3$. Among them, $|T|=3$. Measurement is performed using two bases, and non-zero probabilities are defined as wins. For a binary set $P=\{i,j\}$, the winning set pairs are $(P,P)$, since the sum of the coordinates of the difference vectors is zero. For a ternary set, the winning set pairs are $(T,T^c)$, because $H\mathbf1_T=\mathbf1_{T^c}$.

<a name="s109-02"></a>

### Seven messages are insufficient

A deterministic message is a pair of outputs $(a,b)$. Let the available diagonal messages $(i,i)$ involve $t$ tags. For each binary set among the remaining $6-t$ tags, a non-diagonal message must be assigned individually, hence $t+\binom{6-t}2\le7$, leading to $t\ge3$. Each non-diagonal message can cover exactly $\binom42=6$ triples, while none of the diagonal messages can cover any of them. Therefore, at least four non-diagonal messages are required to obtain $t\le3$. Thus, $t=3$. The three diagonal labels are denoted as $D$, and the remaining three are denoted as $C$. The three pairs in $C$ consume three non-diagonal messages that are entirely within $C$, leaving at most one cross-group message. However, the ternary set $C$ and $D$ respectively require $C\to D$ and $D\to C$, which is contradictory. If the random strategy is perfect, a set of random seeds that fixes the success probability at one can be used under finite inputs. Thus, a lower bound for the same message also holds.

The indicator takes $0,\ldots,5$. Eight messages

$$
(0,0),(0,2),(1,0),(2,2),(2,4),(3,3),(4,1),(5,5)
$$

All preparations are covered. If a binary set avoids the diagonal labels $\{0,2,3,5\}$, it can only be $\{1,4\}$, and may be $(4,1)$. Non-diagonal messages form a four-cycle $0\to2\to4\to1\to0$. The intersection of each ternary set with this four-cycle is non-empty but not a full cycle. Thus, there must be a directed edge leaving the ternary set. This directly yields an upper bound of eight. The fourth paragraph of Appendix O also excludes all $\binom{36}7=8347680$ sets of seven messages one by one.

Form the orthogonal sum of $k$ copies of the six-dimensional construction and $r$ additional one-dimensional basis states. Use the union of the bases for each measurement and choose preparations block by block. Both winning outputs carry a block label. A message useful in one block must choose both outputs there, so it cannot serve another block. The exact costs add to $8k+r$. The projective threshold follows by combining this separation with the five-dimensional simulation in Sections 122 and 123.

<a name="s109-03"></a>

### Any even-dimensional single reflection basis

There are also families that do not allow direct sums. Let $n=2h\ge6$ be taken, and $U=2J/n-I$ be chosen. If a permutation $\pi$ successfully pairs all primary determinants, then for each $I$ there must be $|I\setminus\pi(I)|\le1$. Otherwise, two rows in the submatrix are identical, both being the constant $2/n$. This requires that $\pi$ has at most one non-trivial cycle, and its length can only be 2 or 3. If there are two non-trivial cycles, selecting one index from each to form $I$ violates the necessary condition. If the length of a cycle is at least 4, selecting two non-adjacent indices from it also violates the condition. Hence, there are at least $n-3\ge h$ fixed points. Selecting $h$ of them as $I$ results in the submatrix $2J_h/n-I_h$ becoming singular again, creating a contradiction. By the necessary and sufficient conditions in [Section 108](proof.md#s108), this pair of bases has a strict perfect communication separation for every even-dimensional $n\ge6$.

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

<a name="s116"></a>

## 116. Five-dimensional compressions of a reflection

<a name="s116-00"></a>

Let $e_0,\ldots,e_5$ be the standard basis of $\mathbb C^6$, $\boldsymbol 1=(1,\ldots,1)^t$, $H=J/3-I$, and $f_i=He_i=\boldsymbol 1/3-e_i$. These are two orthonormal bases. For any complex subspace $W$, the orthogonal projection $P_W e_i,P_W f_i$ (after removing the zero vector) yields two sets of rank-1 POVMs. Let $m(W)$ be the minimum number of classical messages required so that these two sets of fixed measurements can be perfectly simulated in all finite preparation support games. The five-dimensional separation in the original paper is precisely $W=e_5^\perp$, and $m(W)>5$ is provided. The six-dimensional game constructed in [Section 109](proof.md#s109) gives $m(\mathbb C^6)\ge8$. The original five-dimensional construction is [R168](references.md#r168).

<a name="s116-01"></a>

### Classification

For $1\le d=\dim W\le4$ we have $m(W)=d$. For $d=5$ the exceptional hyperplanes $W=e_i^\perp$ and $W=f_i^\perp$ have $m(W)=6$. Every other hyperplane $W$ has cost $5$. For $W=\mathbb C^6$ we have $m(W)=8$. Thus the first separation in this family of compressed measurements occurs in dimension five.

For a putative five-message solution choose five distinct indices on each side and a matching. Repetition would prevent the all-one-side transversal from being a basis. Each matching has 32 transversals. For each transversal the cofactor vector $v$ of the five original columns has integer entries after scaling each $f_i$ by three. For $W=z^\perp$ the five projected columns are independent precisely when the original five together with $z$ span the ambient space, or equivalently $v^tz\ne0$. Normalizing the sign and dividing out common integer factors preserve vanishing. This gives 107 nonzero forms up to normalization, as well as the zero form. Discard matchings with an identically singular transversal and merge identical sets of forms. There remain 936 groups.

If all pairings fail, it means that at least one form is zero in each group. Appendix P2 enumerates the resulting finite union of intersections of linear subspaces. The nodes represent the rational row space of the selected forms. After elimination, if a zero form already exists in a group, its conditions are satisfied. If the remaining group has only one direction, it is added to the row space. If there are multiple directions, they are branched out one by one in the shortest group. Rank six excludes non-zero $z$. When all groups satisfy the conditions, the kernel is recorded. Since the coefficients are rational numbers, the same elimination process yields all complex solutions simultaneously. There are a total of 4,799 distinct states. The non-zero solutions consist of exactly twelve straight lines, which are verified against the span lines in $e_i,f_i$ individually. This yields the positions of all successes and failures in five dimensions. For the twelve abnormal straight lines, the coordinate permutation and the symmetry of exchanging the two sets of bases in $H$ reduce them all to $z=e_5$.

When the number of messages exceeds the dimension, the normal state test in [Section 112](proof.md#s112) can still be used. Fixing the decoding labels of any list, if each message fails at a certain state, it is equivalent to selecting an endpoint from each message. All the selected endpoints lie in one proper subspace. This space can be extended into a hyperplane generated by the measurement directions, and it is sufficient to check each of these hyperplanes individually to see if both ends of a message lie outside it. There are 50 such hyperplanes for $W=e_5^\perp$. The following six pairs cover all of them (the index starts from zero).

$$
(3,3),(2,2),(1,1),(0,4),(4,1),(1,5).
$$

There are 107 hyperplanes in the six-dimensional full space, and the following eight pairs cover all of them.

$$
(0,0),(0,2),(1,0),(2,2),(2,4),(3,3),(4,1),(5,5).
$$

Appendix P4 generates normal vectors from integer vectors and verifies them one by one. This corresponds to the five-dimensional failure classification and the lower bound in [Section 109](proof.md#s109) for six-dimensional at least eight messages in finite games. The conclusions of the original paper for dimension 1 to 3 and the lower bound in [Section 112](proof.md#s112) are also applicable. The four-dimensional case is proven as follows.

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

<a name="s121"></a>

## 121. Prior work on preparation and noise bounds

<a name="s121-00"></a>

We use version 2 of Cruzeiro’s paper on perfect games in dimension-bounded communication. Section X discusses the minimum graph rank under three-dimensional complex orthogonality rank, the minimum bipartite graph cover number, and the general separation problem for four-dimensional receiver settings. [Study 024, Sections 113–115](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-024/proof.md#s113) answer the first two problems globally, classify the minimum-order examples and give a sharp 31-term communication inequality. The graph correspondence, the thirteen-ray construction and the eight-setting result for a fixed graph are due to the original authors. Their acknowledgments describe ChatGPT assistance with code, algebraic checks and proposed arguments. See the version history [R172](references.md#r172) and the authors' open problems and acknowledgments [R188](references.md#r188).

Arends enumerated the unique twelve-vertex candidate and excluded a realization over the reals in dimension three. Cabello, Kleinmann and Budroni give the fractional chromatic number of the twelve-vertex graph in their work on state-independent contextuality. Li, Bright, and Ganesh used computational certificates including small non-embeddable subgraphs for both real and complex versions of the minimal Kochen–Specker problem. [Study 024, Section 113](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-024/proof.md#s113) gives the embedding of the obstruction in the twelve-vertex candidate and a separate exclusion over the complex numbers by a negative Gram determinant. Uniqueness of that candidate then yields the thirteen-vertex lower bound. [Study 024, Sections 114–115](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-024/proof.md#s114) combine it with the covering lower bound, rigidity, and explicit tests. We make no claim of priority for equivalent formulations. Arends Proposition 11–12 [R183](references.md#r183) · Cabello et al. Figure 1 [R184](references.md#r184) · Li, Bright, Ganesh’s computation methods [R193](references.md#r193) · Mančinska and Roberson’s study on the thirteen-point diagram [R194](references.md#r194)

The [Left to Solve catalog](references.md#r57) distinguishes mathematical claims from verification requirements. Its [two-setting problem](references.md#r169) permits arbitrary POVMs. The support restrictions and finite reductions here have narrower scope than the general negative answer attributed to [Yi Yu](https://doi.org/10.5281/zenodo.25110949) in [Liuning Peng’s report](https://aixiv.online/abs/2612.04335). No acceptance by the maintainers is claimed.

The preprint by Javanmard, Mirrokni and Woodruff describes Gemini’s role in proof discovery, certification, Lean formalization and writing, and links to the authors’ code. The proof of the balanced symmetry $q$ stability interval and its two endpoints belong to the authors. An independent study on the general Courtade–Kumar mutual information bound was also published in September, and a manuscript on high-noise Fourier concentration estimation appeared in January. [Study 025, Sections 118–120](https://github.com/yangyangguang1991-tech/inequality-problems-01/blob/v1.0.0/entries/PC-IP-01-025/proof.md#s118) derive a clear deficit for the full correlation range, heterogeneous noise versions, and scalar sharp coefficients under single-endpoint constraints from new endpoints. The complex calculation of the procedure in the appendix of this paper is performed here. The verification of external Lean engineering follows the author’s and repository descriptions. The deductions here use the mathematical hypotheses stated above. December original text and AI usage instructions [R195](references.md#r195) · The author’s Lean engineering [R196](references.md#r196) · September mutual information preprint [R197](references.md#r197) · January Fourier concentration results [R198](references.md#r198)

Two manuscripts by Kronheimer and Szabó studied the subsequent applications of Alpöge–Claude splicing on symplectic four-dimensional manifolds, both of which mention the involvement of ChatGPT. The topological conclusions and calculations presented in them belong to their authors, and the communication and inequality theorems in this paper are not based on these topological conclusions. The Reinhardt worst-case point accumulation problem, which is directly adjacent to the previous convex body studies, can also be compared with the author’s Lean repository and the topic registration proposed in Google DeepMind formal-conjectures. There are different evidence scopes among question database registration, the proofs provided by the author, and independent computation. Kronheimer manuscript and source statement [R199](references.md#r199) · Szabó manuscript [R200](references.md#r200) · Reinhardt title registration [R201](references.md#r201) · Author-published convex body proof project [R202](references.md#r202)

For each argument the proof index identifies the corresponding statements and counterexamples. The local file inventory records the exact source and data used here. The old 39 executable certificates are run again, and the programs and output summaries are checked item by item. Five additional independent programs are included below. The parsing reduction in the main text, the theorems in external papers, and the local integer enumeration each have clear dependencies, which can be reviewed separately.

<a name="s122"></a>

## 122. The minimum dimension for two projective settings

<a name="s122-00"></a>

Use the model of [Section 112](proof.md#s112) without shared entanglement. The sender prepares a state from the input. The receiver chooses one of two measurements and must avoid the forbidden outputs. The resource is the number of distinct one-way messages. Allow arbitrary finite input and output alphabets and any promises. Define the cost of a fixed pair of measurements to be the minimum number of messages that suffice for every such game. It suffices to consider games in which the allowed outputs are exactly the outcomes of positive probability.

<a name="s122-01"></a>

### Theorem

For $d\le5$, the cost of each pair of complex $d$-dimensional projective measurements is at most $d$. For each $d\ge6$, there exists a finite game that uses two rank-1 projective measurements, and its cost exceeds $d$. Both assertions permit mixed preparations and shared classical randomness. Yi Yu stated the order-five matrix result in his earlier projective-case note.

First, decompose the image space of each projection, obtaining two sets of orthonormal bases $(e_i)$ and $(f_j)$, and select $U_{ij}=\langle e_i,f_j\rangle$. Use the answer pairs $(i,\pi(i))$ for the classical messages. Perfect support simulation for every preparation is equivalent to the basis condition for every transversal in [Section 112](proof.md#s112). Expand along the selected standard basis vectors, with the condition being

$$
\det U_{I,\pi(I)}\ne0\qquad(I\subseteq[d]).
$$

The empty determinant is one. In a universal table both the all-first and all-second transversals must be bases. Hence the $d$ labels on each side are distinct. The determinant condition characterizes universal perfect support simulation by $d$ messages for two bases. For coarser projective measurements map the refined labels back to the original outcomes. For any finite list of promises the intersection of the probability-one success events has probability one, so shared randomness cannot evade a deterministic obstruction.

The next section proves the matrix proposition in order five. For smaller orders extend $U$ by an identity block to order five. Nonvanishing of the one-by-one minors on the added rows forces the matching identity columns. These pairs can be removed. The six-dimensional examples in [Sections 109](proof.md#s109) and 116 have a cost of exactly eight. To this game, add $d-6$ one-dimensional orthogonal direct sum components shared by two groups of measurements, with each new component using its single basis state as input. Each of these inputs requires a message that is answered on both sides of the component. For the original six-dimensional input, only messages on both sides of the original component can be used, hence the required number is at least $8+(d-6)>d$. This proof uses the projective hypothesis. For a counterexample with general measurements in dimension five see [R168](references.md#r168)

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

<a name="s124"></a>

## 124. Excluded supports for general measurements in dimension four

<a name="s124-01"></a>

### Corollary · Conclusion

In $\mathbb C^4$, if one set of measurements is a rank-1 projective measurement, and the other set is a POVM with at most five non-zero rank-1 elements, then four classical messages suffice to preserve perfect performance. This also applies to measurements obtained by post-processing these measurements using classical outputs. For a finite mixture in which each branch satisfies the hypothesis, one may fix a branch of positive weight, and a positive probability label can be chosen according to the respective output transition probabilities. An outcome forbidden for the mixed measurement cannot occur in such a refinement.

**Proof.** Take the first measurement to be the standard basis. Absorb the weights into the vectors of the second measurement and append zero columns as necessary to obtain a $4\times5$ matrix with orthonormal rows. Complete it to a unitary matrix by adjoining one row. Apply [Section 123](proof.md#s123) and retain the first four rows and their matched columns. The requisite four-dimensional minors occur among the nonvanishing minors of the completed pairing. A zero effect cannot be matched to any retained row. This proves the claim and gives the pairing in [Section 117](proof.md#s117).

Each four-dimensional rank-1 POVM has at least four non-zero elements. When there are exactly four, they form an orthonormal basis. Therefore, if there is a counterexample to the four-dimensional general problem, after the spectrum is subdivided into rank-1 effects, all types involving at most nine non-zero elements in both groups are excluded. Combined with the minimal positive relation reduction in [Section 112](proof.md#s112), if a possible counterexample exists, it must be found between the total number of 10 and 17 , with at most 13 items in each group and at most 680 configurations. For real frames the corresponding bound is 11 effects. An example of a counterexample may have multiple representations. The upper bound here refers to the selectable minimal representation. With a total of ten, there are two types: $4+6$ and $5+5$. For the full negative answer see Yi Yu, Theorem 1, and [the formalization report by Liuning Peng](https://aixiv.online/abs/2612.04335). This conditional support reduction alone does not prove it. For the Left to Solve statement and verification requirements see [R169](references.md#r169)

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

<a name="s126"></a>

## 126. Finite witnesses and a matching bound in even dimensions

<a name="s126-00"></a>

Take $d=2h\ge6$ and $v=\boldsymbol1/\sqrt{2h}$. Two types of normalization methods are used for each game. For each coordinate pair $i,j$, the direction is taken as $e_i-e_j$, and the allowable output for both sets of measurements is $\{i,j\}$. For each $h$ set $T$, take the $\mathbf1_T$ direction. The first group allows $T$, and the second group allows $T^c$, since reflection sends $\mathbf1_T$ to $-\mathbf1_{T^c}$. There are a total of $\binom{2h}{2}+\binom{2h}{h}$ preparations.

Consider any perfect classical decoding, with duplicate messages removed. There are $k$ vertices without self-loops, and $r$ directed edges that are not self-loops. Each pair of vertices without self-loops must have an internal edge, so there are at least $\binom k2$ edges between them. Each $h$-element set must have outgoing edges, hence there are at least $h+1$ distinct starting points for non-self-loops. Otherwise, $h$ points without outgoing edges can be used. There are at least $h+1$ different endpoints for the complement operation. The internal edges use at most $k$ different starting points. Therefore

$$
r\ \ge\ h+1+\max\{0,\tbinom k2-k\}.
$$

The total number of messages is $2h-k+r$. Substituting the lower bound with the piecewise quadratic function shows that if this number is less than $3h-1$, the only possibility is $k=3,\ r=h+1$. At this point, the starting points of each non-self-loop edge are distinct, as are their ending points. The three edges between the three non-self-loop vertices can only form three independent directed cycles. Additionally, there are $2h-3$ points and $h-2$ non-self-loop edges remaining, and at least $h-1$ points have no non-self-loop outgoing edges. By combining the three points on the circle with $h-3$ of them, a $h$-element set without a path to the complement is obtained, which is contradictory. Therefore, at least $3h-1$ messages are required, and the construction in [Section 125](proof.md#s125) exactly meets this requirement.

For odd-dimensional spaces, take the example of an even-dimensional space and a common one-dimensional component direct sum. Adding this direction as an extra preparation forces a new independent message, so the maximum value of $2h+1$ dimension is at least $3h$, which equals the upper bound. Appendix Q2 verifies the finite winning table for $d=6,8,\ldots,18$, and an independent enumeration of the coverage of six times six decoding edges in $d=6$ requires at least eight edges. In general, the upper and lower bounds for $d$ are given by the above argument.

<a name="s130"></a>

## 130. A gap for complete bases and the Tao matrix

<a name="s130-01"></a>

### Theorem · Gap Theorem

The universal support cost $m(U)$ of two orthonormal bases is either $d$ or at least $d+2$. More quantitatively, let $\nu(M)=\dim\ker M$, then

$$
m(U)\ \ge\ d+2\min_{\pi\in S_d}\max_{I\subseteq[d]}\nu(U_{I,\pi(I)}).
$$

The conclusion relates to the general cost of a pair of measurements across all preparations. The witness of the finite hyperplane in [Section 112](proof.md#s112) can be used to verify this cost in a single game.

The response of the decoder is considered as a bipartite graph with $d$ vertices on each side. This graph must have a perfect matching. Otherwise, by Hall’s theorem, there exists a set of vertices on one side with $A$ such that $|N(A)|<|A|$. $A^c$ and $N(A)$ together total less than $d$ vertices, yet cover all edges. Take all basis vectors orthogonal to these vertex marks with non-zero coefficients. Each message fails.

Fix the perfect match in the decoding graph $\pi$, and let $E_I$ and $F_{\pi(I)}$ be the subspaces spanned by the corresponding vectors on both sides. If $k=\nu(U_{I,\pi(I)})$, then

$$
X=E_I\cap F_{\pi(I)}^\perp,\qquad Y=E_I^\perp\cap F_{\pi(I)}
$$

Both are of $k$ dimension, corresponding to the adjoint kernel and the kernel of the chosen matrix respectively. Success is possible on $X$ only at $I\times\pi(I)^c$, and on $Y$ only at $I^c\times\pi(I)$. Each rectangle requires at least $k$ edges. Otherwise, a vector orthogonal to all the selected first sides can be chosen in that subspace. The two rectangles do not intersect, and neither contains any matching edges. Therefore, in addition to the $d$ matching edges, at least $2k$ more edges are required, yielding the formula. If there is no solution using $d$ messages, then there is a $k\ge1$ for each $\pi$, thus excluding $d+1$.

<a name="s130-02"></a>

### The exact cost of the Tao matrix is eight

Set $\omega^3=1,\omega\ne1$ and $S_{ij}=\omega^{e_{ij}}/\sqrt6$, with row exponents $000000,001122,010221,012012,022101,021210$. Eriksson's preprint on squared minors, Theorem 1.3(iv), already gives the count. Of the 720 permutations, 360 encounter one vanishing minor of order two and 360 encounter five. Thus every permutation fails, and the six-message obstruction follows from prior work. The gap theorem then gives the eight-message lower bound. The following eight set of decoding labels achieve the lower bound, and the indicators start from zero.

$$
(0,0),(1,1),(2,4),(3,5),(4,2),(5,3),(0,2),(2,0).
$$

Q5 Use $1+\omega+\omega^2=0$ to expand the integer determinant. Exactly 834 of the six-element subsets of the twelve basis labels are linearly independent. Taking all linearly independent five-element subsets that form hyperplanes yields 342 distinct hyperplanes. For each hyperplane, at least one of the eight groups listed has both endpoints outside it. This proves the upper bound, and also provides a way to achieve the lower bound on finite hyperplane normal state games. Q5 Also the 360/360 counting of the preliminary manuscript on complex computation. This matching model uses only the zero pattern of the minors. Convex hull membership for the vector of squared minors further requires one convex combination to reproduce the values of all minors simultaneously, using orthogonal or permutation matrices as appropriate. See Eriksson's theorem and matrix in [R204](references.md#r204).

For finite games without shared entanglement the proposed threshold is six. Paired minors give a simulation at dimension at most five, and a reflection supplies a separation.
