# Supporting arguments

PC-IP-01-007 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s035"></a>

## 35. Barycentric inequalities for covering a simplex

<a name="s035-01"></a>

### Theorem 25

Let $D=n+1$ and $\Delta_{D-1}=\{x\in\mathbb R^D:x_i\ge0,\ \sum_i x_i=1\}$. Cover the simplex by $D+k$ positive homothets of the same scale. For $k\ge1$ and $D\ge k^2$ with $D\ge2$, divide $D$ as evenly as possible into $k$ integers $h_j\in\{\lfloor D/k\rfloor,\lceil D/k\rceil\}$. Then

$$
\Gamma_{D+k}(\Delta_{D-1})=1-\frac1{D-k+\sum_{j=1}^k1/h_j}.
$$

In particular $k=2$ yields $\Gamma_{n+3}$ for every $n\ge3$. For example $\Gamma_7(\Delta_4)=17/23$, whereas the four-dimensional upper bound of Yu, Gao, He and Wu, Corollary 12 [R60](references.md#r60), is $3/4$. Here $k=1$ recovers their equality and $k=2,\ n=3$ recovers the known $2/3$.

<a name="s035-02"></a>

### Exact criterion for an uncovered point

Let $\delta=1-\lambda>0$. The criterion for a copy in barycentric coordinates is $x_i\ge a_i$ for each $i$, where $\sum a_i=\delta$. On the original simplex, the negative $a_i$ can be changed to zero first, and then the positive components can be reduced to restore the total $\delta$, without reducing the coverage. Therefore, $a_i\ge0$ can be established. Each original vertex $e_i$ must occupy a separate copy, and after normalization, such a copy is exactly $a=\delta e_i$. Write the remaining $k$ copies as $a_{ji}=\delta u_{ji}$. Each row $u_j$ is a probability vector of length $D$.

If there is a missing point, it satisfies all $x_i<\delta$. Write $v_i=1-x_i/\delta$, then $0<v_i\le1$, $\sum v_i=\tau=D-1/\delta$. To omit the $j$ th residual copy, there must be $v_i>1-u_{ji}$ at some $u_{ji}>0$ coordinate. Choose a such coordinate $\phi(j)$ for each row, and define

$$
C(U)=\min_\phi\sum_{i\in\mathrm{im}\phi}\bigl(1-\min_{j:\phi(j)=i}u_{ji}\bigr),\qquad u_{j,\phi(j)}>0.
$$

Thus, all copies cover the original only when $\tau\le C(U)$. Indeed, the missing points must yield a sum strictly greater than that cost. Conversely, when $\tau>C(U)$, each selected coordinate is slightly increased from the corresponding threshold, and all other coordinates are also strictly positive, so that the total remains less than $\tau$. Then, it is continuously supplemented to $\tau$ (with the upper limit of each coordinate being 1, and $\tau<D$). The obtained $v$ provides the actual missing points. The zero coordinate, strict inequality, and endpoints where equality is possible are all included in this argument.

If the supports of two rows overlap, both rows are assigned to the same common coordinate, and the remaining rows are assigned arbitrarily, with each used coordinate cost being less than 1. Hence $C(U)<k-1$. If the supports do not intersect pairwise, $C(U)=k-\sum_j\|u_j\|_\infty$. Given the support sizes of each row $h_j$, the optimal rows must be uniform. Using all columns as evenly as possible $h_j$ minimizes the reciprocal sum (moving each pair with a size difference of at least 2 one step toward the center). When $D\ge k^2$, the obtained reciprocal sum is at most 1, so overlapping supports cannot be improved. This verifies the formula, and it also shows that all optimal normalized residual rows within this interval must be uniformly distributed over mutually disjoint blocks whose sizes differ by at most one, up to row and column permutations. The original covering allows for the movement of those parts that intersect outside the simplex, and uniqueness applies only to the above normalization.

<a name="s035-03"></a>

### Another covering direction

As a consequence, the least scale for covering the reflected simplex $-\Delta_n$ by two positive copies is $n-\lfloor D^2/4\rfloor/D$. In barycentric coordinates this is equivalent to using two boxes with coordinate upper bounds $x_i\le b_{hi}$ to cover $\Delta_n$, with row sum $1+\lambda$. Discard useless boxes. For any useful box clip each coordinate to $[0,1]$, decreasing the row sum if necessary. The row sum can be restored afterward. To cover each $e_i$, at least one of the two rows must take 1 at $i$. Thus, the set of indicators less than 1 are disjoint. Let the sizes be $h,k$, and the maximum deficits of the two rows be $\alpha,\beta$. If both regions are non-empty, covering the edges between coordinates in each region requires $\alpha+\beta\le1$. This condition is also sufficient, because violating it would require the total mass placed in both coordinates to be greater than 1. Two rows can simultaneously save coordinates, up to $\min(h\alpha,k\beta)\le hk/(h+k)\le\lfloor D^2/4\rfloor/D$. A balanced division and a constant deficit within the block yield equality. If one block is empty, only the single-box value is returned. For earlier work on negative homothets, see Yu et al., Section 3, and the references in [R61](references.md#r61). The calculation here is self-contained and makes no priority claim.

<a name="s036"></a>

## 36. Seven and eight copies of a tetrahedron

<a name="s036-01"></a>

### Theorem 26

$\Gamma_7(\Delta_3)=7/11$, $\Gamma_8(\Delta_3)=19/31$. Yu et al. Theorem 14–16 [R62](references.md#r62) provides an upper and lower bound for the former, and an upper bound $8/13$ for the latter. The upper and lower bounds coincide here. All values of $\Gamma_{n+4}(\Delta_n)$ are also obtained for $n\ge3$. Put $D=n+1$. When $D=4,5,6,7,8$ occurs, the sequence is $7/11,67/93,83/107,13/16,31/37$. $D\ge9$ is given by Theorem 25, $k=3$.

<a name="s036-02"></a>

### Matrices attaining the upper bound

Each column represents a barycentric coordinate. Divide every displayed row by the indicated denominator to obtain a probability vector for a residual copy. For seven copies of a tetrahedron, the matrix is $(2,2,0,0),(1,1,1,1),(0,0,2,2)$ with a denominator of 4, $C=5/4$. For eight copies, it is $(24,24,0,0),(22,0,22,4),(7,6,4,31),(0,21,21,6)$ with a denominator of 48, $C=17/12$. Two values can be obtained from $\lambda=1-1/(D-C)$. For $D=5,k=3$, the matrix is $(12,12,2,0,0),(2,2,16,3,3),(0,0,0,13,13)$ with a denominator of 26, $C=37/26$. For $D=6,k=3$, the matrix is $(16,16,16,0,0,0),(1,1,1,33,6,6),(0,0,0,6,21,21)$, the denominator is 48, $C=37/24$. $D=7,8$ uses non-intersecting balanced blocks, which are assigned to $C=5/3,11/6$ respectively. Appendix E directly checks these matrices according to all allowed assignments.

<a name="s036-03"></a>

### Excluding better continuous covers

Let the desired upper bound of the cost be the fraction $U_0/V_0>1$. If a column has all $k$ rows positive, and the given cost for that column is less than 1, it can be excluded. Otherwise, list all positive row numbers for each column and arrange them in descending order of their values. Equalities can be arbitrarily broken. Zeros are not recorded. Such a sequence of numbers is selected from $k$ numbers without repetition, and $0,\ldots,k-1$ numbers are chosen. Duplicate entries are removed using column permutations and row renames. After fixing a particular arrangement, the difference between adjacent values is represented by continuous non-negative variables, and the difference between the last value and zero is also retained. Each matrix entry is the sum of the variables in that column from the current position to the end, without the need for discrete real-valued centers.

In column $i$, select a non-empty prefix to indicate that all rows in that coordinate are omitted from the prefix. The cost is the matrix term $1$ minus the matrix term of the last row of the prefix. When the union of the prefixes in each column covers all rows, a cost upper bound is generated. Traversing all such choices is equivalent to an assignment: expanding the assignment into a prefix does not increase the cost. Choosing any assignment that covers the prefix also does not increase the cost. If the last row of a selected prefix has already been covered by other columns, the prefix can be shortened without increasing the cost. Therefore, in the verification, only the options that cannot be shortened in this way are retained, and no items are omitted.

Scale the column variables by $V_0$ times, and let $q$ be the common lower bound of the row sums. In each retained coverage choice, if $h$ columns are used, the sum of the $h$ last terms must not exceed $V_0h-U_0$. These constraints correspond to "cost at least $U_0/V_0$". Each arrangement now only needs to maximize the linear variables $q$. Appendix E precisely proves that its maximum value does not exceed $V_0$ using rational numbers. If there is a probability matrix where the cost is strictly greater than the target, all cost constraints have positive slack. By further amplifying the positive matrix term, $q>V_0$ is obtained, leading to a contradiction. Allowing the closed difference variable to be zero only expands the verified feasible set. The linear program starts with the zero solution as the initial feasible solution. Finally, integer checks ensure that the dual variables are non-negative, and all inequalities and the upper bound of the dual objective are satisfied. Therefore, the conclusion does not rely on the "optimal" indicator provided by the solver.

According to $(D,k)=(4,3),(4,4),(5,3),(6,3),(7,3),(8,3)$ arrangement, the number of distinct permutations is $96,5151,290,766,1796,3891$. The number of permutations that a closed linear program can achieve the proven upper bound is $2,1,1,1,6,1$. This statistic does not refer to the number of geometrically different optimal coverings. All decisive numerical operations in the certificate are integers.

<a name="s041"></a>

## 41. Equal scales in a linear range of dimensions

<a name="s041-01"></a>

### Theorem 30

The balanced partition formula in [Section 35](proof.md#s035) also holds for $D\ge4k-4$ ($k\ge2,\ D\ge k$). Therefore, when the total number of copies is $D+k$ and $D=d+1$, the additional number of copies $k$ can be proportional to the dimension. Let $L(D,k)$ be the sum of reciprocals after $D$ is evenly divided into $k$ positive integers, with the convention $L(D,0)=0$, then $\Gamma_{D+k}(\Delta_{D-1})=1-1/(D-k+L(D,k))$. The normalized optimal residual copies must still have non-overlapping and balanced uniform supports.

Let $M(D,k)=\sup_U C(U)$. The definition is provided in [Section 35](proof.md#s035). As long as a column has at least two rows that are positive, all rows where the column is positive are assigned to it, and the cost is strictly less than 1. The remaining rows in that column are all zero, so only the $D-1$ column remains, with at most $k-2$ rows. Adding a new row does not reduce the optimal assignment cost (removing that row from any assignment does not increase the cost), thus the matrix satisfies $C(U)<1+M(D-1,k-2)$. In the disjoint case, the maximum cost is $k-L(D,k)$. Only $L(D,k)-L(D-1,k-2)\le1$ needs to be verified, and then induction with step 2 according to $k$ is performed. $D-1$ satisfies the dimension conditions of the next layer. $k=0,1$ can be calculated directly, $k=2$ is covered in [Section 35](proof.md#s035), $k=3,D=8$ can also be found in [Section 36](proof.md#s036), and the remaining $k=3,D\ge9$ has been proved.

For $k\ge4$, treat the number of rows as a real variable $x$, and use line segment interpolation $L(D,x)$. On the fixed interval of $h=\lfloor D/x\rfloor$, the linear equation is $[(2h+1)x-D]/[h(h+1)]$. The slope at each point increases with $x$, and this line segment is the upper envelope of all the above linear equations (also taken as $L(D,0)=0$). If $D\ge4k$, then the slope of $x\le k$ is at most $9/20$. Moreover $L(D-1,k-2)\ge L(D,k-2)$, thus the required difference is at most $9/10$. If $D=4k-b,\ 1\le b\le4$, then there is $L(D,k)=k/4+b/12$. For $L(D-1,k-2)$, use the linear lower bound $(k-2)/4-(7-b)/20$ of $h=4$. The difference is at most $17/20+b/30\le59/60<1$. The strictness eliminates all overlapping supports. This sufficient dimension range is not claimed to be the optimal boundary.

For D vertices and k extra copies the balanced partition formula holds for D at least k squared, and also for k at least two with D at least 4k minus 4. The two tetrahedral factors are 7/11 and 19/31.