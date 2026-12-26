# Thirty-two translates of a five-dimensional cube with one corner cut off

Yang-Guang Yang

## Abstract

Let $H$ be the convex hull of all but one vertex of a five-dimensional cube. We prove that the least common factor for a cover of $H$ by thirty-two translates of a positive homothet is $7/12$. The upper bound is explicit. The lower bound is computer-assisted. We derive strict linear constraints on ten overlapping triples. A finite list of integer identities and an independent combinatorial check exclude every strict improvement. No symmetry of a putative covering is assumed.

## 1. Geometry and the matching cover

An affine change of coordinates puts the missing vertex at the origin and gives
$$
H=\{x\in[0,1]^5:\sum_i x_i\ge1\}.
$$
Indeed the cutting plane meets the edges from zero at their other endpoints and creates no new vertices. Write $s$ for the common factor and $t=1-s$. We use translates of $sH$ without rotations.

**Theorem.** The minimum $s$ for thirty-two translates is $7/12$.

For the construction set $h=1/12$, $s=1/2+h$ and $t=1/2-h$. Take one translate with translation vector zero. For every nonempty subset $S$ of the five coordinates use a translate with entries $t$ on $S$ and entries $-a_{S,i}$ off $S$, where $a_{S,i}=0$ if $|S|=1$ and $a_{S,i}=h$ otherwise. A point of the cube belongs to this translate exactly when
$$
\begin{aligned}
&x_i\ge t\quad(i\in S),\qquad x_i\le s-a_{S,i}\quad(i\notin S),\\
&\sum_i x_i\ge s+|S|t-\sum_{i\notin S}a_{S,i}.
\end{aligned}\tag{1}
$$
A point of $H$ with all coordinates at most $s$ is covered by $sH$. If just one exceeds $s$, use its singleton and $s+t=1$. If at least two exceed $s$, put $S=\{i:x_i>1/2\}$. The coordinate bounds hold and
$$
\sum_i x_i>|S|/2+2h=s+|S|t-(5-|S|)h .
$$
This proves coverage, including coordinates exactly at a cutoff.

## 2. Necessary inequalities for a strict improvement

Suppose a smaller scale is possible. We may assume $1/2<s<7/12$ by enlarging every copy about one of its own points. Each of the 31 nonzero vertices requires a different translate because two vertices differ by one in some coordinate. Reserve one translate for each, indexed by its set $S$ of ones. Write the last translate as $w+sH$. For a reserved copy we can decrease each translation coordinate on $S$ to $t$, since it was at least $t$ and the new upper endpoint is still one. This relaxes the required sum. All other translation entries are nonpositive. Thus (1) is valid with unspecified $a_{S,i}\ge0$.

For every $i$, the point with coordinate $i$ zero and the other four equal to $1/4$ lies in $H$ and has every coordinate less than $t$. Only the last translate can cover it, forcing $w_i\le0$. Therefore a coordinate strictly above $s$ excludes the last translate and must belong to $S$ in any covering copy.

Put $h=s-1/2$. If $|S|\ge2$ and $i\notin S$, set all coordinates of $S$ just above $s$, coordinate $i$ just below $t$ and all other coordinates zero. This point belongs to $H$ and forces the reserved copy for $S$. Hence $a_{S,i}\le s-t=2h$ by passage to the limit. For $A=S^c$ with $|A|\le3$ define
$$
b_{A,i}=a_{S,i}/h-1,\qquad B_A=\sum_{i\in A}b_{A,i},\qquad z=1/(2h)-6 .
$$
All 55 shift variables lie in $[-1,1]$ and $z>0$. Set $B_\varnothing=0$.

For a three-element set $U$, put $P=U^c$, choose any $A\subseteq U$ and put $T=U\setminus A$. For every nonempty $X\subseteq T$ mark one element $i(X)$ of $X$. Define
$$
v_i=\min_{X:\ i(X)=i} b_{A\cup X,i}\qquad(i\in T).
$$
Each minimum includes the singleton $X=\{i\}$. We claim that every marking satisfies
$$
B_A\ge z+\sum_{i\in T}v_i . \tag{2}
$$
Set both coordinates of $P$ just above $s$, those of $A$ to zero and those of $T$ just above $1/2-hv_i$. All coordinates stay in the cube for sufficiently small positive slack. The first two alone have sum greater than one. Any covering copy must contain $P$ in its one-set and omit $A$. Omitting a further nonempty $X$ of $T$ would violate the upper bound in (1) at its mark, since $s-a_{(A\cup X)^c,i}=1/2-hb_{A\cup X,i}$. Thus only the copy with one-set $P\cup T$ can work. As slack goes to zero its excess over the required sum in (1) tends to
$$
-1/2+6h+h\left(B_A-\sum_{i\in T}v_i\right).
$$
Nonnegativity gives (2), also when $T$ is empty. The ten triples must share a single array. There are 34 markings per triple, counting the empty assignment once.

## 3. Reducing the marked tests

For a triple use $s_i=b_{\{i\},i}$, $p_{ij}=b_{\{i,j\},i}$ and $t_i=b_{U,i}$. These subscripted symbols denote shift variables. First set $z=0$ in (2). All the resulting comparisons are strict. A simultaneous contraction of the array puts it inside the open box and preserves these inequalities, by homogeneity. The minima are continuous, so the strict comparisons persist in an open ball. The singleton values may be taken distinct and ordered increasingly by a relabeling of the five coordinates. All the other ties in the tests below, including zero values of nonzero linear fields, lie on finitely many proper hyperplanes and can be avoided in the same ball.

When $A=U$, (2) requires $\sum_i t_i>0$ in this strict system. When $T=\{i\}$ it requires $p_{jk}+p_{kj}>t_i$ with $\{j,k\}=U\setminus\{i\}$. When $A=\{i\}$ the two possible marks of $\{j,k\}$ give
$$
s_i>\min(p_{ji},t_j)+p_{ki},\qquad
s_i>p_{ji}+\min(p_{ki},t_k).
$$
This explains the two branches below. For $A=\varnothing$ first assign the singleton and pair marks. Write $a_i$ for the minimum assigned to $i$ so far. Assigning $U$ itself to $i$ changes their sum $S$ to $S-a_i+\min(a_i,t_i)$.

Consider an ordered triple. In the rest of the proof $z_0=0$. Retain $z$ as the common scalar in the branch inequalities. For each of its pairs $i<j$ choose one of three labels using this rule in order.

- Label zero requires $p_{ij}>s_i$.
- Label one requires $p_{ij}<s_i$ and $p_{ji}>s_j$.
- Label two requires $p_{ij}<s_i$ and $p_{ji}<s_j$.

The same pair has exactly the same label in every triple which uses it. In the empty-set test a pair of the first two kinds can always be sent to an endpoint where it does not lower a minimum. Changing an arbitrary assignment to this one can only increase the sum of minima. It is enough to enumerate both orientations for the pairs of label two. At a vertex incident to two such pairs choose the order of the two corresponding entries. This determines all the minima in the reduced test.

For each reduced assignment impose that the sum of the three minima is at most $-z$. For a strictly feasible original array these comparisons at $z_0$ are strict. Indeed, if the sum $S$ of the proper minima were at least $-z_0$, assigning the last subset to each of the three positions in turn would require $t_i<a_i-z_0-S$. Summing yields $\sum_i t_i<-3z_0-2S\le-z_0$, contrary to the terminal sum. This also checks the boundary sign at zero.

For each singleton $i$ with remaining labels $j,k$ choose a branch according to the sign of
$$
p_{ji}+p_{ki}+z-s_i .
$$
On the negative branch there is no additional cap. On the positive branch impose
$$
t_j+p_{ki}+z\le s_i,\qquad t_k+p_{ji}+z\le s_i .
$$
In both cases include the branch sign, allowing equality in the indicated direction. Always impose
$$
\sum_i t_i\ge z,\qquad t_i+z\le p_{jk}+p_{kj}\quad(i\text{ in the triple}).
$$
These are the singleton caps and the direct two-element and terminal tests derived above. Every comparison on the chosen branch is strict at the perturbed point with $z_0$. In particular the positive branch uses a row with a **positive** coefficient of $z$. Its inclusion is justified by the open-array argument. Increasing $z$ slightly from $z_0$ preserves every selected inequality, simultaneously on all ten triples. This is why one may still discard a system proved to have upper bound $z_0$.

## 4. Exact exclusion

Replacing signs by weak inequalities produces 320 local systems before solving. For a check on this count, zero, one, two and three pairs of label two give $8,12,12,8$ choices respectively including the orders of two incident entries. There are eight singleton branch choices. The first test for a positive $z$ retains 59 systems. Use 45 fields. Take the three singleton variables. On each pair $i<j$ include $p_{ij},p_{ji}$ and the sums and differences of any two of $s_i,s_j,p_{ij},p_{ji}$ in that order. This gives fourteen per pair. Use the same order whenever a pair occurs in two triples. For each oriented field $f$ take $z=0$, replace $|x_i|\le1$ by $|x_i|\le\rho$ on every shift, impose $0\le\rho\le1$, and bound $3\rho+f$. Both signs are used. Substitution of $\rho=1$ gives the required bound on $f$. The origin is feasible, so two projected open intervals can be disjoint only if a zero endpoint forces opposite signs. The projected box count after deleting any with an empty open interval is 59.

Require both strict overlap on common fields and equality of the pair labels. Before branching, delete any option on an unassigned triple if some other unassigned triple has no compatible option. Repeat until no further deletion occurs. A common array retains a compatible option everywhere by induction. Choose the unassigned triple with the shortest remaining list with ties resolved by lexicographic order. At depth three or greater also bound the common $z$ on the joint system of the triples already chosen, identifying shared slots by the underlying subset and its member. Discard only on an upper certificate at most $z_0$. This includes the last level if reached. Every exclusion preserves the implication from a putative open common array to a surviving branch.

For clarity, with variables $x$ consisting of all the distinct shifts and the scalar $z$ (or the auxiliary scalar for projection), each row reads $r\cdot x+b\ge0$. For a target $w$ the verifier obtains a nonnegative integer combination of the original rows and the final scalar nonnegativity row, then checks the exact coefficient vector and constant
$$
(-d w,\ B),\qquad d>0 .
$$
It follows that $w\cdot x\le B/d$. The construction uses integer pivots, but validity of the upper bounds uses only these identities. In particular a stationary tableau without verified multipliers would not suffice.

The visit counts, including the root and counting each call before its tests, are
$$
1,\ 59,\ 563,\ 1576,\ 979,\ 56,\ 9 .
$$
The search stops before depth seven. This contradicts strict feasibility of (2) at zero and therefore excludes $s<7/12$. The construction in Section 1 proves the theorem. The file Reduced-Checks.py performs the entire exclusion with integer and rational arithmetic. This result concerns one missing corner with one extra copy. Other deletion patterns use separate tests.

## 5. An integer verification without optimization

A second program, Dual-Checks.py, reads Triple-Dual.json. It does not import the optimizer. It constructs each original branch row as a signed sum of individual slots. It takes a different route to the compatibility graph, checking just the signs actually used in exclusions. The generic array may also be taken off the finitely many hyperplanes on which a field vanishes. Thus a nonzero field certified nonpositive at threshold zero is strictly negative there. Oppositely signed certificates on the same field exclude joint feasibility on the open ball.

For each local or joint rejection the checker adds positive integer multiples of available rows and verifies that the only surviving coefficient is strictly negative on $z$. For each certified field sign it removes $z$ and checks that the sum is a strictly negative multiple of the listed field. The box rows are unnecessary in these identities. At a zero objective bound positive constant terms cannot occur in a nonnegative combination. In a projected bound of three, the only positive constant comes from $1-\rho$, with coefficient three times the target multiplier. The remaining coefficient of $\rho$ is then already exact. All other rows carrying a positive $\rho$ coefficient are absent.

The data use labels zero through four. A variable for subset $A$ with distinguished member $i$ has identifier
$$
1+i+5\sum_{j\in A}2^j .
$$
Identifier 1000 denotes $z$. Each row starts with its positive integer multiplier and lists the signed identifiers of its terms. Local systems use labels zero through two. The checker substitutes the actual labels for every triple, validates all stored rejections, and repeats the exhaustive search by ordinary set intersection. A surviving complete assignment raises an error. The two programs have a shared mathematical reduction but different arithmetic and search implementations. Neither uses floating-point feasibility decisions.

## 6. Reproducibility and scope

With Python 3.11 or later, run **python -I -B Dual-Checks.py** with Triple-Dual.json beside the script and assertions enabled. The checker verifies 261 local exclusions, 1556 field inequalities and 2174 joint exclusions. It uses no external package. Its expected output is Dual-Checks.txt. To generate the complete certificate again, copy Reduced-Checks.py into a clean directory and run **python -I -B Reduced-Checks.py --export** there. Compare the exported JSON with the supplied data. The generator and verifier use different implementations. The geometric reduction and the proof that the branches exhaust all possibilities are mathematical parts of the argument.

The general results of [Liu, He and Wu](https://doi.org/10.3390/math14234364) give background on attainment and rationality for rational polytopes. The present calculation concerns the specific common factor for a hull with one missing vertex and a fixed number of translates. Results on [illumination of bodies with prescribed cube corners](https://hexagonmath.org/pdf/2612.01032v1#page=9) concern a separate counting question. No assertion is made here about optimality with more missing corners or in higher dimensions.

## 7. An independent check using strict orders

The scale $7/12$ for thirty-two translates in dimension five can also be verified using only strict comparisons on the original shift variables. The data are shared with the integer verifier. The row construction and the global exclusion are separate.

**Lemma.** If a smaller common scale is possible, the table of strict rows used by Strict-Orders.py has a consistent selection, one branch on every triple.

**Proof.** Use the generic array of the five-dimensional argument, after setting the threshold equal to zero. Write $s_i$ for a singleton, $p_{ij}$ for the entry at $i$ in a pair and $t_i$ for the entry at $i$ in the triple. The inequality for the full triple gives $\sum t_i>0$. The tests leaving one member free give $p_{jk}+p_{kj}>t_i$. For each singleton $i$ compare $p_{ji}+p_{ki}$ with $s_i$. If larger, the two possible marks of the other pair force $t_j+p_{ki}<s_i$ and $t_k+p_{ji}<s_i$. If smaller the two tests already hold. All these signs can be taken strict by genericity.

For an arbitrary orientation of the three pairs write $a_i$ for the smallest assigned value at $i$, including the singleton. If $S=\sum a_i\ge0$, assigning the remaining triple successively to each of its three members forces $t_i<a_i-S$ for each $i$. This gives $\sum t_i<-2S\le0$, a contradiction. Thus all eight orientations give strictly negative sums.

Order the three values $s_i,p_{ij},p_{ik}$ at every vertex. The six orders at each of the three vertices and the three singleton comparison signs give $6^3 2^3=1728$ cases for a fixed order of the singleton values. The program writes the strict comparisons for each case and tests all eight orientations. It then groups the cases by the common branch identifiers in the supplied certificate. For each identifier it keeps only rows occurring in **every** fine case in that group. The pair labels are determined by comparisons on that pair alone and agree on overlaps. Thus the asserted selection must exist.

In this verifier all terms involving the scalar threshold are erased. Every remaining row is strictly positive on its branch. A nonempty sum with positive multipliers cannot be the zero form. A sum equal to a positive multiple of the negative of a field forces that field strictly negative. These two rules check all the stored contradictions and signs by direct addition. Distinct labels are substituted before checking a joint sum. Opposite forced signs on one field and incompatible pair labels both forbid simultaneous choices.

The last step treats each joint exclusion as a forbidden partial assignment. Discard an exclusion if any of its required choices is no longer possible. Remove a matched choice from an exclusion when the branch fixes it. When only one choice is left in an exclusion, that choice must be deleted. Also delete any option missing a compatible neighbor in any other group. All deletions preserve any complete solution. On stabilization branch on a smallest group, breaking ties in reverse lexicographic order. The recursion tries all its options and rejects a surviving full assignment as an error.

The supplied run checks 320 groups of fine cases, 261 local contradictions, 1556 signed field identities and 2174 joint contradictions. The node counts, starting at depth zero, are
$$
1,\ 59,\ 496,\ 1623,\ 4019,\ 22060,\ 45412,\ 69453,\ 155636,\ 72415 .
$$
There is no complete choice. This second search does not use the vertex order of the original search for resolving ties. It uses the same integer data and geometric reduction. The geometric argument remains necessary. No independence of the data is assumed.
