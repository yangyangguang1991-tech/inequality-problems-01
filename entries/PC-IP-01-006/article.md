# Cross-polytopes with a few extra copies

Yang-Guang Yang

## Question

When does the optimal common scale for the unit cross-polytope first decrease as copies are added beyond twice the dimension?

## Result and approach

Write $O_d=\{x:\sum_i|x_i|\le1\}$ and let $\Gamma_m$ denote the least common scale for $m$ translates. For $d\ge3$ the two proposed formulas are
$$
\Gamma_{2d+3}(O_d)=\frac{d-1}{d},\qquad
\Gamma_{2d+4}(O_d)=\frac{2d-3}{2d-1}.
$$
The proof separates copies forced by vertices from the free centers. When a fifth extra copy is allowed a homological obstruction to a particular extension can arise. That obstruction alone gives neither a covering construction nor the optimal covering factor. In a rank-five example every vertex of every optimal image fiber obstructs rounding with a mark restricted to the free coordinates. In the same example a successful rounding must change a saturated sign even when any coordinate can be marked.

## Scope and attribution

The conjectures are due to Joós. No conclusion for five extra copies in dimension at least six follows from a partial enumeration.

## The cutoff for the unrestricted rounding test

The local test from Section 44 succeeds with at most two free coordinates and at most five rows. It can fail with three free coordinates and four rows. This concerns biased rounding alone.

**Proof.** For one coordinate round to the nearer sign. In two coordinates reflect and exchange axes so that $x=(u,v)$ with $1\ge u\ge v\ge0$. A row $b$ with entries of modulus at most one covers the mark $(s,i)$ if

$$
b\cdot(s-x)>\max(1,2s_i b_i).
$$

Suppose the mark at $(+,+)$ of index two is covered. Both coefficients must be positive. Writing them as $a,b$ in coordinate order gives $a(1-u)>b(1+v)$, so $1<2(1-u)/(1+v)$ and $2u+v<1$. Assume this necessary condition. No row covers both marks at $(+,+)$ since its score there is at most the sum of its coefficients. A row reaching that vertex cannot reach another vertex, as reversing a sign leaves at most one positive contribution of size at most one.

Consider a row covering marks at two different vertices. Opposite vertices are impossible since the average score is at most $u+v<1$. The common coordinate $i$ must have negative sign and negative coefficient to contribute more than one on average. Put $a=|b_i|$, $d=|b_j|$ for the other coordinate $j$, and $p=x_i$, $q=x_j$. The lesser score implies $a(1+p)-d(1-q)>1$. To cover mark $i$ at either vertex would require $d(1+q)>a(1-p)$. Together these give

$$
1<a\left(1+p-\frac{(1-p)(1-q)}{1+q}\right)=\frac{2a(p+q)}{1+q},
$$

contrary to $2p+q\le2u+v<1$. Thus such a row covers only mark $j$ at both ends. No row covers more than two marks.

Two rows are required at $(+,+)$, leaving three to cover six marks without duplication. If both marks at $(-,-)$ use one row, the other two must each cover both marks at a single mixed vertex, since mixed vertices are opposite. At $(+,-)$ this is impossible. Writing $a=b_1$, $d=-b_2$, a score above one and above $2d$ forces $a,d>0$. Then $a(1-u)>d(1-v)$ and $d(1+v)>a(1+u)$ are incompatible. If the marks at $(-,-)$ use distinct rows, each row must also cover a mark at the adjacent vertex obtained by flipping its marked coordinate. The two remaining marks are opposite, again impossible.

The four rows in Section 32 cover every mark in dimension three with positive margin. Repeating a row gives failure with five rows. This rules out unrestricted rounding as a sufficient general argument. The next example tests whether a favorable optimal fiber can restore the argument.

## An obstruction on every optimal fiber vertex

The linear program of Section 44 has a stronger limitation. For every $d\ge6$ there is a five-row matrix with entries in $[-1,1]$ and rank five such that every vertex of every optimal image fiber has four free coordinates and every rounding of those coordinates fails the marked-coordinate test when the mark must be free. The conclusion concerns a specific proof strategy for the five extra balls.

**Construction.** Use the four rows of Section 32 and a balancing fifth row. Set
$$
B=\begin{pmatrix}
-1&-1&-1/2\\
1/2&1&-1\\
1&-1/2&1/2\\
-1/2&1&1\\
0&-1/2&0
\end{pmatrix},\quad x=(1/8,7/16,1/16)^\top,\quad
b=(0,0,0,1,-1)^\top/32 .
$$
Let $\eta=1/2048$. Take $A$ with consecutive columns $B,b,-Bx-\eta\mathbf1$ followed by zeros. Every entry has absolute value at most one, since $\|Bx\|_\infty=19/32$. The column sums of $B$ and $b$ vanish. The first three rows of $B$ have determinant $15/8$, so the first four columns of $A$ are independent. The fifth makes the full matrix have rank five.

**Why the perturbation matters.** Without the negative shift of the fifth column the objective would vanish throughout the feasible set. Negating the signs reverses the row scores. For example, taking all first five signs negative in the unperturbed matrix and marking position one gives maximum score minus threshold $-3/32$. Hence one cannot infer simultaneous failure at both offsets from a calculation at one offset.

With the shift, $\mathbf1^\top Ay=-5\eta y_5$. Minimization on $Ay\le0$ inside the cube forces $y_5=1$, since $(x,0,1,0,\ldots,0)$ is feasible. Every optimum thus satisfies
$$
-4\eta\mathbf1\le B u+b y_4\le\eta\mathbf1,\qquad u=(y_1,y_2,y_3)^\top-x ,
$$
where the lower bound follows from the zero sum of the middle vector. In the first three rows $b$ vanishes. Each cofactor of the leading three-by-three block has absolute value at most two. Hence $\|u\|_\infty\le3\cdot2\cdot4\eta/(15/8)<13\eta$. The fourth row then gives $|y_4|\le32(4+39)\eta<1$. Thus the first four coordinates are strictly interior. In any optimal image fiber $Ay=z$ they are uniquely determined by $z$, since $y_5=1$ and the first four columns are independent. At every vertex of the fiber every coordinate after the fifth is saturated.

**Failure for all free marks.** For signs $s\in\{-1,1\}^3$ the minimum over the first three marks of
$$
\max_{j\le4}\{[B(s-x)]_j-(2s_iB_{ji}-1)_+\}
$$
is at least $17/16$ by direct substitution. In binary order with the first sign changing fastest from minus to plus, the eight values in units of $1/32$ are $67,34,34,34,35,34,34,34$. The fourth sign contributes at most $1/32$ in absolute value and the last nonzero column introduces the shift $-\eta$. For the fourth mark the positive-part penalty vanishes, so any of the previous bounds suffices. Thus for each rounding and every free mark the maximum of the row score minus its threshold is at least $1/32-\eta>0$. This excludes even a favorable choice of optimal image and fiber vertex as a universal proof strategy. The next argument separates the effect of marking a saturated coordinate from that of changing its sign.

## Allowing a saturated mark still forces a change of sign

For the matrix just constructed the rounding fails even if any coordinate may be marked, as long as the saturated signs at a vertex of an optimal image fiber are retained. In fact it is enough to retain the fifth sign alone.

**Proof.** The first four marks were covered by the preceding calculation. For the fifth mark the only threshold above one is in row one, where it is $2430/2048$. A later mark has all thresholds equal to one. In the same binary order for the first three signs as above, choose the rows
$$
1,\ 3,\ 2,\ 2,\ 1,\ 3,\ 4,\ 3 .
$$
With $s_5=1$, the lower bounds on the chosen row scores in units of $1/2048$, minimized over $s_4$, are respectively
$$
6335,\ 2175,\ 2175,\ 4223,\ 4287,\ 4223,\ 4159,\ 2175 .
$$
Indeed the only selected row affected by $s_4$ is the fourth. Direct substitution gives the list. Thus even the relaxed test fails. In contrast the five signs $(1,-1,-1,-1,-1)$ give row scores $(-191,1921,1921,-4287,641)/2048$, below one for every row. The zero columns are immaterial. This proves that changing a saturated coordinate can be indispensable in the rounding strategy. It gives no lower bound for the covering question without that restriction.

## Persistence for dense matrices

The obstruction persists on a relatively open family of five-row matrices in each dimension $d\ge6$. All entries can be nonzero and strictly inside $[-1,1]$, and all columns distinct. For the relaxed rounding test the saturated signs must still be retained.

**Proof.** Start with the displayed five columns followed by zeros. The first four columns have rank four and their common left null space is generated by the all-ones vector. For nearby matrices $C$ let $\ell$ be the continuous choice of this null vector normalized by $\sum\ell_i=5$, using the first four columns alone. It is strictly positive. Impose the open inequalities $\ell^TC_j<0$ for $j\ge5$. These are feasible arbitrarily close to the example. Scale all first five columns slightly toward zero, give the zero columns small distinct negative entries, then perturb within the strict conditions to avoid every zero entry and coincident pair of columns.

For fixed last coordinates $y_j$, $j\ge5$, put $z=Cy\le0$. If $L=\min_i\ell_i$, then
$$
\mathbf1^T z\ge\ell^T z/L
=\sum_{j\ge5}\ell^TC_j y_j/L
\ge\sum_{j\ge5}\ell^TC_j/L .
$$
Take $y_j=1$ for $j\ge5$. To attain the bound prescribe $z$ supported at any index of minimum $\ell_i$, with value $\sum_{j\ge5}\ell^TC_j/L$ there. The first four columns span the required hyperplane $\ell^\perp$ for the residual after subtracting the fixed columns. The unique solution for the first four variables is strictly interior for all sufficiently close matrices. Indeed at the original matrix each of the five possible prescribed vectors has one entry $-5\eta$ and the others zero. The earlier cofactor bounds put every solution strictly inside the cube. Each of the five solutions depends continuously on the matrix, even if the minimizing index changes. Every optimal image is a convex combination of the prescribed minimizing images, by equality in the first inequality, and every optimum has all last coordinates one by strict negativity. Thus the first four coordinates remain interior for every optimal image.

The rounded sign tests are finitely many strict inequalities with positive margins against every choice of mark, since at the base matrix coordinates beyond the fifth contribute zero. The successful sign change has strict margins as well. Continuity preserves both conclusions. Rank five persists by the nonvanishing minor. This rules out an explanation based on repeated columns, zero entries or a forced equality at the rounding threshold.

## An exact linear cost for changing saturated signs

No bound independent of the dimension on the number of changed saturated signs suffices for the rounding procedure, even with a freely chosen mark. For each $N\ge2$ a rank-five example in dimension $N+4$ has minimum number of such changes exactly
$$
\left\lceil\frac{191N}{2430}\right\rceil .
$$
The count is the same for every optimal image and vertex of its fiber.

**Construction.** Keep $B,b,x,\eta$ from the rank-five example. Split its fifth column into $N$ equal columns $a/(2048N)$, where
$$
a=2048(-Bx-\eta\mathbf1)=(1215,-897,127,-897,447)^T.
$$
The objective is $-5\eta$ times the average of the last $N$ coordinates. The choice with first four coordinates $(x,0)$ and last coordinates one is feasible. Thus all last coordinates equal one in every optimum, and the first four are interior by the same fiber calculation. For the rounded last signs write $t=1-2k/N$, where $k$ of them have been reversed. Their contribution in units of $1/2048$ is $ta$. A mark at any of these columns or at column four leaves every threshold at one since $N\ge2$.

**Lower bound.** Suppose $t>1024/1215$. In the same binary order of the first three signs as before, the following rows violate the respective tests. The four entries in each line correspond to marking positions one, two, three or any later position. The displayed array lists row indices.
$$
\begin{pmatrix}
1&1&1&1\\
1&3&3&3\\
2&1&1&2\\
2&2&2&2\\
1&1&1&1\\
3&3&3&3\\
4&4&4&4\\
4&3&3&3
\end{pmatrix}.
$$
To check it, for each specified row $j$ add $2048(Bs)_j$ for the first three signs $s$, subtract $2048|b_j|$, add $1024a_j/1215$ for positive $a_j$ and $a_j$ otherwise, and subtract $2048\max(1,2s_i B_{ji})$ for the mark $i$, using $2048$ for a later mark. The minima among the displayed occurrences of rows one through four are respectively $0,127,127\cdot1024/1215,63$. The only zero uses row one, with strictly larger actual contribution. This proves failure independent of the fourth sign.

**Attainment.** If $-1\le t\le1024/1215$, use signs $(1,-1,-1,-1)$ on the first four columns and mark position one. After subtracting the first four columns' contributions from the thresholds, the allowances in the same units are
$$
(1024,1024,2048,7232,960)^T .
$$
These dominate $ta$ coordinate by coordinate. This proves feasibility and the exact count. The result excludes any method based solely on boundedly many repairs to these optimal fibers. It leaves global sign selection available.

## Unequal splits and persistence of the exact count

Replace the equal pieces of the last column by $\omega_j a/2048$ with $\omega_j>0$, $\sum_j\omega_j=1$ and $\max_j\omega_j\le1024/1215$. Order the weights decreasingly. The exact minimum number of changed saturated signs is
$$
k_*=\min\{k:\omega_1+\cdots+\omega_k\ge191/2430\}.
$$
This minimizes the number of changes over all marks and all optimal fibers. More generally a specified set of changes is feasible for some choice of the first four signs and mark exactly when its total weight reaches that threshold.

**Proof.** The objective now fixes a weighted average at its maximum of one. Positivity of all weights forces every split coordinate to equal one. The first four coordinates have the same feasible optimal fiber as before. No split entry has absolute value greater than $1/2$, so marking a split coordinate never raises a threshold. For a changed set of mass $u$, put $t=1-2u$ in the row table. It excludes $u<191/2430$ and the attaining signs work on the full remaining interval. The first $k$ weights maximize the mass over sets of size $k$.

If the top $k_*$ weights strictly exceed the threshold, the count persists on a relatively open family of dense matrices with distinct columns. The earlier positive null-vector argument applies to the split columns individually, fixing them all at one and keeping the other four variables interior. At the weighted example all tests with fewer changes fail strictly, and there are finitely many tests. For the specified attaining signs all five inequalities hold strictly when $-1\le t<1024/1215$, by the displayed allowances. These strict comparisons survive a sufficiently small perturbation, since the marked thresholds are continuous. Perturbing into the interior of the entry constraints while avoiding zero entries and coincident columns gives the claim. The openness assertion makes no claim at equality for the top weights.

## Removing the cap on the largest piece

The exact feasibility condition and the minimum count above hold for every positive split of total weight one, including a single unsplit column. No upper bound on the individual weights is needed. In fact for arbitrary nonnegative costs $c_j$ of reversing the saturated signs, the optimum cost is exactly
$$
\min_{J:\ \sum_{j\in J}\omega_j\ge191/2430}\ \sum_{j\in J} c_j .
$$
The hypotheses on the image fiber and the availability of a free mark are unchanged.

**Proof.** The only point to check is necessity when a split coordinate is marked and the changed mass is less than the cutoff. In units of $1/2048$, its threshold in row one is at most $2430$ and in every other row it is $2048$ because $2|a_j|<2048$ for rows two to five. Use the fourth column of the eight-row obstruction table. A witness in row one occurs only for the first and fifth sign triples. The first four column contributions there are $5120$ and $3072$, respectively, independent of the fourth sign. Adding $1215t>1024$ still gives strict failure even against the largest allowed threshold. All other witness rows are unaffected. The attaining choice always marks the first coordinate, so the converse never required an upper cap. The weighted cost formula follows by minimizing over the exact feasible sets.

For positive integer costs bounded by a total $C$ this also gives a finite computation with at most $(C+1)N$ updates. Store at each integer budget the greatest reachable mass. Start at zero at all budgets and for each column update in decreasing budget order by comparing the old value with its mass plus the value at the reduced budget, when affordable. Induction on the columns gives the claimed state meaning. The first budget reaching the cutoff gives the answer. The count and the cost concern this rounding family, leaving the geometric optimum for five additional copies unresolved.

## Bit complexity of minimum-cost repair

Let $\alpha=191/2430$. With rational weights and nonnegative integer costs the repair test includes exact partition as a special case. Given positive integers $a_i$ of sum $2T$, use weights $\alpha a_i/T$ of costs $a_i$ and one more weight $1-2\alpha$ of cost $T+1$. All weights are positive and sum to one. A repair of cost at most $T$ cannot use the last piece and must select integers summing to exactly $T$. Conversely such a selection repairs the signs. The reduction uses the unrestricted size of the extra piece.

There is also a multiplicative approximation with running time polynomial in the input length and $1/\epsilon$ for rational $0<\epsilon<1$. Include every zero-cost piece first. If these already suffice, the optimum is zero. Otherwise for each distinct positive cost $B$ discard all more expensive pieces, set $K=\epsilon B/N$ for the original piece count $N$ and replace the remaining costs by $\lfloor c_j/K\rfloor$. Use the preceding budget recursion, retaining a minimizing set by backtracking and using the exact rational weights. Ignore infeasible choices of $B$. Return the candidate of smallest original cost.

For $B$ equal to the largest cost used by an optimal set, that set is retained and $B$ is at most its total cost $C_*$. The chosen rounded cost is at most $C_*/K$. Restoring original costs adds at most $NK=\epsilon B$ in the original units, so the returned cost is at most $(1+\epsilon)C_*$. The total rounded budget is at most $N^2/\epsilon$ in every pass. All weights may be cleared with the product of their denominators, whose bit length is at most the sum of the individual bit lengths. Thus the use of exact weight comparisons preserves polynomial bit complexity. This solves the approximation question for the specified repair family independently of the unresolved geometric optimum.

## Exact cardinality and bounded pieces

The minimum-cost test remains at least as hard as partition when all split weights are at most $1/2$. In the preceding reduction replace the extra weight by two halves of that weight, each of cost $T+1$. Neither can be selected within budget. The other weights are at most $2\alpha<1/2$. Thus the same equivalence holds with the size restriction.

A separate variant prescribes exactly $k$ reversals. The same approximation ratio holds for nonnegative rational costs and positive rational weights in this variant. First check feasibility using the $k$ largest weights. Test the possibility of zero cost in the same way among free pieces. In each positive-cost pass retain the free pieces as candidates, without forcing their selection. For each cardinality from zero through $k$ and each rounded budget store the greatest attainable mass or an infeasibility marker. At cardinality zero initialize every budget to zero. When processing a piece, compare skipping it with adding its weight to the entry one cardinality lower at the reduced budget. Update cardinalities in decreasing order, including when the rounded cost is zero. Induction gives the exact best mass at every state. At cardinality $k$ return a least feasible budget with a witnessing set. In the pass guessing the optimum's largest cost, the same loss estimate $kK\le NK$ applies. Clearing denominators in the costs also has polynomial bit complexity. This proves the guarantee, including the case where selecting every free piece would violate the cardinality constraint.

## Repair with nearly equal weights and a prescribed size

Even the following simultaneous restrictions admit a direct reduction from partition. Fix rational $\eta>0$ and $\xi>0$. Require every weight to be at most $\eta$, and the ratio of the largest to the smallest to be at most $1+\xi$. Prescribe the exact number of reversals. The costs in the construction are positive integers.

Let the input be $n$ positive integers of sum $2T$. Choose $k$ a multiple of 191 with $k\ge n$ and $2\alpha/k\le\eta$. Put $N=k/\alpha$, an integer. Form $2k$ integers $b_i$ by appending zeros to the input. Choose a positive integer $M$ so large that $2T/M\le\min(1,\xi)$. For the first $2k$ pieces give piece $i$ cost $M+b_i$ and weight
$$
\alpha(M+b_i)/(kM+T).
$$
Give each of the other $N-2k$ pieces cost $kM+T+1$ and weight $1/N$. The first group has total mass $2\alpha$. Its average weight is $1/N$ and its ratio of extremes is at most $1+2T/M$. Thus all the stated size conditions hold.

With budget $kM+T$, reaching the repair threshold $\alpha$ forces equality in the budget and forbids the second group. Among exactly $k$ choices this means that the original selected integers sum to $T$. Conversely any witness to partition can be completed to size $k$ with the appended zeros since $2k-n\ge k$. For fixed restrictions this uses polynomially many bits. In fact taking $M>2T$ also forces the cardinality without prescribing it, since a sum of $j$ selected costs lies between $jM$ and $jM+2T$. This concerns the mass test for repair. It does not assert that all optimal geometric coverings come from this family.

## Repair with simultaneous quotas on nested groups

The cost approximation remains valid under a laminar system of lower and upper counts. This permits different local budgets on the number of sign reversals, as long as any two groups are disjoint or one contains the other. Include the entire set as the root, append all singleton leaves and use unrestricted counts on added nodes. Intersect quotas on duplicate sets. A prescribed total count is allowed. For rational nonnegative costs, rational weights and $0<\epsilon<1$, there is a polynomial-time algorithm in the input length and $1/\epsilon$ with cost at most $1+\epsilon$ times optimal and no violation of the mass or count constraints.

At a leaf use the two states of skipping and taking the piece. Given integer costs, store at a node the largest weight attainable for each exact count and exact cost within a budget cap. Missing states have value minus infinity. Merge children one at a time, adding counts, costs and weights and keeping the largest weight for each resulting pair. Apply the node quotas after the last merge. The children partition their parent, so induction gives all optima at that node. Predecessors reconstruct a choice. Empty groups, if present, are first tested at count zero. Ignoring costs in these tables decides feasibility. Allowing only zero-cost choices in the take states detects a zero optimum without forcing any free piece.

In the positive case guess the largest selected cost $B$ among the distinct positive costs. Forbid taking more expensive pieces but keep their leaves for the group tests. With $N$ pieces use integer costs $\lfloor Nc_i/(\epsilon B)\rfloor$ for allowed choices and cap the total at $\lfloor N^2/\epsilon\rfloor$. At the root use a least rounded cost reaching the mass threshold. Return the least actual cost among feasible guesses. For the correct guess an optimum is preserved, and restoring costs loses less than $\epsilon B$ across its competitor, giving the ratio. The tables and all pairwise merges have polynomial size. Clearing weight denominators uses at most the sum of their bit lengths for the common denominator.

Arbitrary overlapping upper quotas already allow an independent set constraint. Give the vertices of a graph weight $1/N$ and impose at most one reversal on each edge and exactly $k$ in total. Whenever $k/N$ meets the threshold, feasibility is exactly existence of an independent set of size at least $k$. Even at the fixed threshold $\alpha$ this encodes every instance with $1\le k\le N$ by adding $N$ isolated vertices, doubling the vertex count and increasing $k$ by $N$. This separates the two discrete constraint classes without a claim about unrestricted geometric covers.

## Overlapping quotas of bounded incidence treewidth

The same cost guarantee extends to overlapping groups when a decomposition of bounded incidence treewidth is supplied. A group may have arbitrarily many pieces. The graph has a vertex for each piece and each group, with edges for membership. A tree decomposition is a tree of bags covering all vertices and edges, in which the bags containing a given vertex form a connected subtree. Suppose every bag has size at most $w+1$, for fixed $w$.

**Algorithm and proof.** Root the tree and use empty root and leaf bags. Subdivide each edge by first removing vertices outside the intersection then adding the missing vertices of the other bag, viewed from child to parent. Replace nodes of larger branching by binary trees of copies of their bag, so that at a join both children have the parent bag. Assign each graph edge to one bag containing its ends and insert a copy just above that bag to process this edge. Use separate copies for distinct edges. These operations preserve connectedness and the width bound and increase the description by only a polynomial factor.

Apply the integer cost rounding above. At a bag store a bit for each present piece, a count from zero to $N$ for each present group, and an exact cost up to the cap. The count records selected incident edges already processed, meaning edges to pieces whose bit is one. The cost includes only pieces already forgotten. For each such state keep the largest mass of the forgotten selected pieces. Require all forgotten group quotas to have been met. Impossible states are omitted.

Start empty at zero. A new piece may have either allowed bit, and a new group starts at count zero. Processing a membership adds the piece bit to the group count. On forgetting a piece charge its mass and cost according to its bit. On forgetting a group check its quota. Every incident edge has been processed by then, by connectedness of the bags. At a join require identical bits, then add corresponding counts, costs and masses. The processed edges are disjoint in the two branches. A forgotten vertex in one cannot occur in the other by connectedness. Thus the two choices can be combined freely once the bits agree. This proves the table description inductively. Taking the largest mass at fixed state is safe because the only constraint using this mass is a lower threshold.

Each table has at most $(2N+2)^{w+1}(1+\lfloor N^2/\epsilon\rfloor)$ states for a positive cost guess. Pairwise merging, the zero-cost test and recovery from predecessors therefore give a fully polynomial approximation scheme at fixed width by the same rounding argument. A global count can be included by adjoining one group vertex to every bag. There is no width restriction on the graph used in the general hardness example.

## Covering literature

The general rationality and attainment results for rational polytopes of [Liu, He and Wu](https://doi.org/10.3390/math14234364) provide background for this covering problem. The exact numerical comparisons here require additional geometric arguments.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
