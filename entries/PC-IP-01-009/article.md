# Fractional covering costs of graph bodies and polytopes

Yang-Guang Yang

## Question

When is a vertex or torus measure optimal for bounding a fractional covering cost?

## Result and approach

Let $G$ be finite, simple and nonempty. Form the convex hull of the coordinate unit polydisks supported on its maximal independent sets. For this complex graph body the proposed fractional cost is
$$
g_f(K_G)=\sum_{S\text{ maximal independent}}2^{|S|}.
$$
The real Hanner comparison instead uses half the vertex count. For the hypersimplex the competing terms are one half of $\binom nk$, $\binom n{k-1}$ and $\binom n{k+1}$. Each equality requires both a dual lower bound and a covering argument, even when no finite cover realizes the infimum. The formula and nonattainment extend to smooth centrally symmetric factors with flat arcs. The formula and strict nonattainment extend to all centrally symmetric nonpolygonal disks, including those with corners.

## Scope and attribution

Weights in a fractional cover measure multiplicity. A lower bound from a test measure also applies to ordinary covers. Equality in the relaxation needs its own construction.

## Replacing circular factors by smooth disks

**Proposition.** For a nonempty finite simple graph $G$, replace each unit disk in the graph body by a centrally symmetric smooth strictly convex planar body $B_i$ centered at zero. Write $K$ for the convex hull of coordinate products on maximal independent sets $S$, with inactive coordinates zero. Then

$$
g_f(K)=\sum_S 2^{|S|}.
$$

Finite positive weighted covers approach the infimum. No weighted cover of finite cost attains it, even with Borel weights.

**Proof.** Use normalized boundary length measures as in Section 62. For each $S$ take their product on the corresponding product of boundaries. A strict copy cannot meet two different such products. Choose adjacent vertices in the two respective set differences and subtract supporting functionals taking value one on the chosen boundary coordinates. The difference has absolute value at most one on $K$ yet separates the two chosen points by two. Each coordinate projection is $B_i$. Thus a copy of scale $r$ meets one product in measure at most $(r/2)^{|S|}$, strictly less for positive measure, by Section 62. Weighting each product by $2^{|S|}$ gives captured mass strictly below $r$. Integration proves the lower bound and nonattainment. Central symmetry handles either sign.

For the upper bound take $2m+1$ equally spaced Euclidean directions in each active plane and use their products with individual weight $m^{-|S|}$. Every boundary point has a unique normal. At least $m$ directions have negative inner product with it, so enter the interior for small positive steps. Otherwise separate a sequence of exterior points and pass to a limit of unit separating normals. Each boundary product point therefore has illuminating directions of total weight at least one. Every point of $K$ is a finite convex combination of such points. Illuminating one summand of positive coefficient illuminates the combination. Section 56 converts this finite weighted system to strict copies. The upper costs tend to the displayed sum. The graph model and prior illumination results are credited there.

## Smooth factors with flat boundary segments

In the graph formula above one can drop strict convexity from every factor. The key fact is that a smooth centrally symmetric planar disk $B$ with normalized Euclidean boundary length $\mu$ satisfies
$$
\mu(\partial B\cap(z+rB))<r/2,\qquad 0<r<1 .
$$
The proof also applies to the planar estimate used for ordinary product covers.

**Proof.** The outward unit normal $n(x)$ is continuous and satisfies $n(x)\cdot z>0$ at every captured boundary point. If the intersection is nonempty, $z\ne0$. The normals turn monotonically once around the boundary. The points where this product is positive form an open boundary arc of length at most half the perimeter by central symmetry. Let $\Gamma$ be the closed subarc from the first to the last captured point, with endpoints $x,y$. Empty intersections and singletons are immediate. Thus $\Gamma$ is the shorter arc and its total normal rotation is strictly less than $\pi$.

Set $q=\|x-y\|_B/2\le r$ and $M=(x+y)/2$. Then $\Gamma\subset M+qB$. Indeed approximate $B$ by smooth strictly convex centrally symmetric disks, using convolution of the support function with smooth approximate identities on the circle and addition of a vanishing Euclidean disk. Approximate both endpoints on their rays from the origin. Radial functions converge uniformly by two-sided homothetic inclusions. The corresponding shorter arcs converge as well, since in each case the shorter arc is precisely the one spanned by the smaller angular interval between the rays. Apply the two-endpoint containment from Section 62 to those arcs and pass to the limit. For that containment the approximating endpoints need only have half chord norm below one.

The arc and its reflection about $M$ bound a convex set, possibly a segment. Indeed the two arcs lie on opposite sides of the chord and the oriented tangent angle is nondecreasing, including the turns at the joins. At each join the turn is $\pi$ minus the rotation along $\Gamma$, which is positive. The enclosed set is therefore a proper subset of the smooth disk $M+qB$. By the width integral for perimeter, counting a segment twice, $2\,\mathrm{length}(\Gamma)<q\,\mathrm{per}(B)$. This proves the strict estimate.

The graph separation uses central symmetry. The construction by illumination uses only the unique normal. With the strict estimate just proved, the graph formula and nonattainment for Borel weights both follow for smooth centrally symmetric factors, including factors with line segments on their boundaries.

**Related counterexamples.** [Schejter](https://arxiv.org/abs/2612.09159) gives a complex body in dimension two whose fractional illumination number exceeds that of the bidisk and constructs counterexamples to the ordinary illumination conjecture in complex dimension at least four. Illumination counts directions, with multiplicity weights in the fractional version. The cost here also depends on the sizes of the covering copies. The product hypotheses in the result above are essential to the argument.

## Graph products of nonpolygonal symmetric disks

The same formula and nonattainment hold whenever every factor is centrally symmetric and is not a polygon. Corners and line segments may occur together.

### A strict length bound in the presence of corners

Let $B$ be any origin-symmetric convex disk in the plane. A translate $z+rB$, $0<r<1$, captures at most $r/2$ of its Euclidean boundary length. Equality requires a parallelogram.

**Proof.** At every captured point all outward unit normals $u$ satisfy $u\cdot z\ge(1-r)h_B(u)>0$. If there are at least two such points, traverse the boundary in normal order, cutting at a support point with normal opposite to $z$. Normal directions at a point form a closed interval in this order, and opposite points have opposite intervals. The first and last captured points $x,y$ delimit an arc $\Gamma$ with total turn strictly less than $\pi$, contained in the open half of this traversal where all normals have positive dot product with $z$. In particular it is the shorter arc, since an arc of half the perimeter has opposite endpoints. Put $q=\|x-y\|_B/2\le r$ and $M=(x+y)/2$. The preceding radial approximation proof uses no regularity of the limit disk for the inclusion $\Gamma\subset M+qB$.

Reflection about $M$ closes the arc to a convex curve. For example, approximate the two endpoints on their rays as before. The doubled arcs bound convex sets for smooth strictly convex approximations and converge to the doubled arc, with the enclosed sets converging to its convex hull. A collinear arc gives a doubled segment. Otherwise the two arcs lie on opposite sides of the chord and give the boundary of that hull. Equivalently the tangent angle is nondecreasing even at the two joins. Integration of widths gives $2\,\mathrm{length}(\Gamma)\le q\,\mathrm{per}(B)$, with equality only if the hull equals $M+qB$, since proper inclusion strictly decreases some open interval of widths.

In the equality case the arc is shared with this homothet. At a regular point in the interior of the arc the two outward normals agree, since the arc has the same oriented traversal. For that normal $u$ we have $(1-q)h_B(u)=u\cdot M$. Every such support line thus passes through $P=M/(1-q)$. If $P$ is exterior there are at most two supporting lines through it, by the two extreme rays from $P$. An interior point has none. If $P$ is on the boundary, a support line through $P$ meeting a second point contains a boundary segment from $P$, again with at most two possible lines. Regular points distinct from $P$ are dense on the arc, since jumps of the tangent angle are countable. Thus the whole arc lies in at most two lines. Its reflection completes the boundary of a two-dimensional centrally symmetric polygon with at most four sides. Necessarily $B$ is a parallelogram.

### Selecting regular normals

Call a direction regular if it supports the disk at some point with a unique normal. For a disk that is not a polygon there are infinitely many regular directions even modulo antipodes. Otherwise density would put the boundary on finitely many support lines. Any finite number may be chosen from an infinite set of these directions so that no normal cone contains two chosen directions, even allowing antipodal changes. Indeed a regular direction can belong to a nontrivial cone only at an endpoint of its exposed face, and there are at most two endpoints. A direction interior to such a cone exposes only the corner and cannot be regular. Each of these cones thus rules out at most its two endpoints among regular directions. This excludes only finitely many directions at each step. The same argument works for any sufficiently large finite pool, since the number excluded per step is bounded by an absolute constant.

### The graph calculation

For the lower bound repeat the separation of maximal independent sets above. Strictness of the projected length estimate applies in every factor. Thus every positive scale captures strictly less than its cost under the indicated test measure, giving strictness by integration also for a putative minimizing Borel measure.

In each active plane take $m\ge2$ regular directions as just selected, and use both perpendicular unit vectors for each. At a given boundary point at most one of the $m$ directions modulo antipodes meets its normal cone. In every other pair one vector has strictly negative product with every normal there and so enters the interior. For an interior point every direction works. On a maximal independent set $S$ take products of these choices with zero inactive components and assign weight $(m-1)^{-|S|}$ per product. Thus every boundary product point is illuminated to weight at least one. Entering the relative interior of its coordinate product suffices, since this relative interior is contained in a strict concentric contraction of $K$ point by point and the origin is interior to $K$. As above a positive summand in a convex representation suffices to illuminate any point. The finite weighted conversion of Section 56 gives an upper bound $\sum_S(2m/(m-1))^{|S|}$. Letting $m$ grow proves the assertion.

## A uniform arc deficit including corners

Let $B$ be a centrally symmetric disk in the plane, centered at zero, other than a parallelogram. Write $P$ for its Euclidean perimeter. For each $0<b<1$ there is $\rho_b<1$ such that the boundary length intercepted by any $z+rB$, $0<r\le b$, is at most $\rho_b rP/2$. This statement includes symmetric polygons other than parallelograms.

**Proof.** Suppose the ratio tends to one. Enclose the intercepted set in the short arc $\Gamma$ with endpoints $x,y$ as above. Write $q=\|x-y\|_B/2\le r$, $M=(x+y)/2$. The arc and its reflection about $M$ bound a convex set inside $M+qB$, counting a segment twice. Consequently $q/r\to1$ and twice the arc length divided by $q$ tends to $P$. Take subsequences of endpoints and scales.

If the limit of $q$ is positive, the limiting arc has length at most $bP/2<P/2$. Use an arclength parametrization to pass to the limit in the containment and doubled perimeter. The equality argument with the shared supports above would make $B$ a parallelogram.

Otherwise the arc shrinks to one point $x_0$. Translate by $-M$ and scale by $1/q$. The resulting arcs have bounded length and lie in $B$. Their subsequential limits consist of at most two segments with a common endpoint. Here are details to include accumulation of corners. Parametrize the original boundary counterclockwise by arclength on a neighborhood of $x_0$. Its unit tangent exists almost everywhere and admits one-sided limits at the parameter of $x_0$, by monotonicity of the tangent angle. On either open side the tangent differs almost everywhere from the corresponding limiting vector by $o(1)$ uniformly as the neighborhood shrinks. Split each arc at $x_0$ if it contains that point. After division by $q$ pass to limits of the two lengths, allowing a missing part to have length zero. Integration of the tangent on each piece bounds the distance from its straight parametrization by $o(1)$ times its bounded rescaled length. This proves the claimed convergence.

The convex hull of the limit and its negative has at most four vertices, since the two arc endpoints were opposite after centering. It lies in $B$ and has perimeter $P$ by continuity of the width integral under Hausdorff convergence. Equality forces the hull to be $B$ itself, again impossible. This excludes both limits and proves the uniform estimate.

**Consequence for graph bodies.** In the graph formula for nonpolygonal symmetric factors let $W$ be the integrated cost and $W_0=\sum_S 2^{|S|}$. With $\rho_b$ the maximum of the finitely many factor constants,
$$
\int_{\{r\le b\}}r\,d\mu\le\frac{W-W_0}{1-\rho_b}.
$$
Indeed in the separated test measure each copy can meet the support belonging to at most one maximal independent set. For a set of size $k$ the mass intercepted is at most $2^k(\rho_b r/2)^k\le\rho_b r$ for $r\le b$, by the product of normalized boundary lengths. For larger scales the old bound is $r$. Integration proves the estimate even for a Borel distribution of scales.

## An exact small-scale intercept constant

Let $R_B(b)$ be the supremum of twice the intercepted arclength divided by $rP$, over all translates of $rB$ with $0<r\le b$. For a boundary point $x$, let $u_-(x),u_+(x)$ be the incoming and outgoing Euclidean unit tangents in counterclockwise orientation. Then
$$
\lim_{b\downarrow0}R_B(b)=\frac4{P\,\kappa},\qquad
\kappa=\inf_{x\in\partial B,\ 0\le t\le1}
\|t u_-(x)+(1-t)u_+(x)\|_B.
$$
In particular for a smooth symmetric disk the limit is four times its maximum Euclidean radius divided by its perimeter. For a polygon the calculation uses only finitely many line segments joining the unit tangents at successive sides. When $B$ is a polygon the formula for the limit holds exactly for every sufficiently small $b$.

**Proof.** Apply the short-arc construction in the preceding argument. For an arc of positive length $L$ and chord $y-x$, let $q=\|y-x\|_B/2$. The translate centered at the chord midpoint with scale $q$ contains the whole arc. Conversely the enclosing arc of an intercepted set has $q\le r$. The ratio for that set is thus bounded by
$$
4/(P\|(y-x)/L\|_B).
$$
The arc length is at most $qP/2$ and tends uniformly to zero with $b$. Along every shrinking sequence pass to a limiting point and a limiting proportion of arc on either side of it. By the one-sided tangent argument the normalized chord tends to the corresponding convex combination in the formula. This proves the upper bound. Conversely, fix a point and a proportion $t$, and take arcs with those proportions on its two sides and lengths tending to zero. Their midpoint translates give the reverse bound for each fixed pair. In particular all these norms are at least $4/P$, so the reciprocal is well defined.

For a smooth boundary the tangents traverse the entire unit circle by the supporting-line theorem. For a polygon take $bP/2$ smaller than the shortest side. Each enclosing arc uses at most two incident sides, and its normalized chord is exactly a combination of their tangents. Every such combination is obtainable at arbitrarily small positive length. This proves the stated exactness.

## The first curvature correction for smooth disks

Assume the centrally symmetric boundary has a regular $C^3$ arclength parametrization $\gamma$ and positive Euclidean curvature. Write $R$ for the maximum Euclidean radius. Let $K$ be the largest curvature among the points where the unit tangent points in a direction of maximum radius of the disk. Then
$$
R_B(b)=\frac{4R}{P}\left(1+\frac{K^2R^2}{6}b^2+o(b^2)\right).
$$
The relevant curvature is taken at the center of the short arc in arclength, which need not be the radial extremum itself.

**Proof.** Put $N=\|\cdot\|_B$ and $u=\gamma'$. At arclength midpoint $t$ an arc of length $L$ has chord divided by length
$$
w=u(t)+L^2\gamma'''(t)/24+o(L^2)
$$
uniformly by compactness. Its minimum possible scale is $L N(w)/2$ by the short-arc argument. The function $N$ is differentiable with continuous derivative off zero by regularity and transversality of rays to the boundary. At a minimizing direction for $N$ on the Euclidean circle its gradient is parallel to $u$ and equals $u/R$ by homogeneity. Since $u\cdot\gamma'''=-|\gamma''|^2$, the quadratic correction to $N(w)$ at such a point is $-L^2|\gamma''|^2/(24R)$.

The chord bound gives $L\le(2R+o(1))b$ uniformly for eligible arcs by the uniform expansion. To bound the supremum take arcs within $o(b^2)$ of its value and pass to limiting midpoints. Each limit minimizes $N(u)$ by the leading constant. Use $N(u(t))\ge1/R$ at the varying midpoints and continuity of the quadratic coefficient to obtain the upper bound on $4/(P N(w))$. Conversely fix a minimizing midpoint of curvature $K$ and solve $L N(w)=2b$ near zero by the positive derivative there. The enclosing midpoint translate meets the entire arc. Substitution of $L\sim2Rb$ gives the reverse inequality. For a Euclidean disk this recovers the coefficient $1/6$ in $\arcsin(b)/b$.

## A fourth-order intercept and displacement of the midpoint

Assume a regular $C^6$ boundary of positive curvature. In arclength write
$$
\begin{aligned}
f&=N(u),\quad g=DN(u)[\gamma'''/24],\\
h&=DN(u)[\gamma^{(5)}/1920]
 +\tfrac12D^2N(u)[\gamma'''/24,\gamma'''/24],\\
A&=4g/f^2,\qquad B=16h/f^4-32g^2/f^5 .
\end{aligned}
$$
Assume the minima of $f$ are nondegenerate. Among them keep the points minimizing $A$, with common value $A_0$. Put $f_0=\min f$ and let $B_0$ be the least value of $B-(A')^2/(2f'')$ at the retained points. Then
$$
R_B(b)=\frac4{P f_0}\left[
1-\frac{A_0}{f_0}b^2+
\left(\frac{A_0^2}{f_0^2}-\frac{B_0}{f_0}\right)b^4+o(b^4)\right].
$$
The letter $B$ in the coefficient denotes a scalar function. The subscript of $R_B$ still denotes the disk.

**Proof.** Averaging the tangent on the centered interval shows that the norm of the normalized chord is $f+gL^2+hL^4+o(L^4)$ uniformly with one derivative in the midpoint. Near the minima $g<0$ by positive curvature and the preceding gradient calculation. Thus for small lengths the norm decreases with length there, by differentiating the chord average. Outside any fixed neighborhood of the minima compactness excludes optimality. The intercept optimum consequently uses the largest permitted length at each competing midpoint. Solving $L(f+gL^2+hL^4+o(L^4))=2b$ gives $L=2b/f-8gb^3/f^4+O(b^5)$ with one derivative. The norm at this length is $f+Ab^2+Bb^4+o(b^4)$.

There are finitely many minima since they are isolated and the parameter circle is compact. Near each one, say $t_0$, the stationary equation gives $t=t_0-b^2 A'(t_0)/f''(t_0)+o(b^2)$. Existence of a local minimum follows by minimizing on a small closed interval whose endpoints have larger limiting values. Substitution subtracts $(A')^2/(2f'')$ from the fourth coefficient. Compare the finitely many values successively at orders two and four, then invert the resulting minimum. The displacement term is needed even when the leading tangent and the second coefficient are known.

## Analytic and degenerate minimizing directions

For a real analytic strictly convex boundary of positive curvature with nondegenerate minima of $f$, the optimized intercept has a convergent power series in $b^2$ near zero. Indeed the norm is analytic off zero by radial transversality. The normalized centered chord is even and analytic in length. Solving the length equation by the analytic implicit function theorem gives an odd analytic function of $b$ at each competing midpoint. Its substituted norm $G(t,w)$ is analytic in midpoint and $w=b^2$, with
$$
G(t,w)=f(t)+w A(t)+O(w^2).
$$
The preceding localization and monotonicity in length still apply. Each minimum gives an analytic stationary branch by $f''>0$. There are finitely many. The difference of any two branch values is either identically zero or has a constant sign for all sufficiently small positive $w$ by its first nonzero coefficient. The reciprocal of a minimizing branch gives the assertion.

One loss of nondegeneracy has an explicit different exponent. Suppose at an isolated minimizing midpoint $t_0$,
$$
f(t_0+x)=f_0+c x^{2m}+O(x^{2m+1}),\quad
c>0,\quad m\ge2,\quad a=A'(t_0)\ne0 .
$$
Write $\rho=w^{1/(2m-1)}$ and let $v$ be the unique real root of $2mc v^{2m-1}+a=0$. The local minimizing value is
$$
f_0+w A(t_0)-(2m-1)c v^{2m}w^{2m/(2m-1)}
+O(\rho^{2m+1}).
$$
In fact the stationary equation forces $|x|=O(\rho)$ by its leading derivative. Substituting $x=\rho y$ and dividing by $\rho^{2m-1}$ yields an analytic equation whose limiting root $v$ is simple. Thus $x=\rho(v+O(\rho))$ and the minimizing value has a convergent expansion in $\rho$. The negative correction follows from $cv^{2m}+av=-(2m-1)cv^{2m}$. If all minimizing directions are of these types, use a common root parameter for their finitely many denominators, compare the resulting series and invert as above. This includes ties among distinct local minima. No assertion about a flat arc is needed.

## A stationary quadratic correction at a flat minimum

Suppose instead that $A'(t_0)=0$, $A''(t_0)=-2a<0$ and the first nonconstant term of $f$ is $c x^{2m}$ as above, with $m\ge2$. Put $\rho=w^{1/(2m-2)}$ and $v=(a/(mc))^{1/(2m-2)}$. The local minimizing value is
$$
G(t_0,w)-(m-1)c v^{2m}\rho^{2m}+O(\rho^{2m+1}).
$$
There are two competing analytic branches in $\rho$ with midpoint displacements $\pm v\rho+O(\rho^2)$. Keeping $G(t_0,w)$ intact includes the term of order $w^2$ when $m=2$.

**Proof.** Subtract the value at the center. The difference is
$$
cx^{2m}-awx^2+O(|x|^{2m+1}+w|x|^3+w^2|x|).
$$
For $|x|\ge C\rho$ sufficiently close to zero and $C$ large, the positive leading term dominates. In fact the last error divided by $|x|^{2m}$ is $O(\rho^{2m-3})$ there. A local minimum on a small fixed closed neighborhood must approach the center by isolation. Set $x=\rho y$ and divide the difference by $\rho^{2m}$. The rescaled expression extends analytically to $\rho=0$ for bounded $y$ and limits to $cy^{2m}-ay^2$. Its two minima at $\pm v$ are nondegenerate and strictly below the value at zero. Compactness localizes minimizers to their neighborhoods. The implicit function theorem gives both branches, and their analytic values are either identical or eventually ordered by the first unequal coefficient. Substitution gives the formula.

## Analytic minima of arbitrary multiplicity

Under the analytic intercept hypotheses above, keep the localization and the strict length monotonicity near the minimizing set. The minimum of $G(t,w)$ and its reciprocal have convergent series in $w^{1/N}$ for some positive integer $N$ near $w=0$ on the positive side. No condition on the first perturbing derivative at a degenerate minimum is necessary. If $f$ is nonconstant and the zeros of its derivative at the minima have orders $d_j$, one may take $N$ to be the least common multiple of the integers from one through $\max_j d_j$.

**Proof.** At a minimum $t_0$ complexify the real analytic function $P(x,w)=\partial_t G(t_0+x,w)$. For nonconstant $f$ its zeros at $w=0$ are isolated. Choose a small closed disk in $x$ centered at zero containing only that zero and with no zeros on the circle. For small complex $w$ the number of zeros inside, counted with multiplicity, stays equal to the order $d$ at zero. The first $d$ power sums of these zeros are holomorphic in $w$ by the contour integrals of $x^k P_x/P$ divided by $2\pi\mathrm i$. Newton's identities thus produce a monic polynomial of degree $d$ with holomorphic coefficients and exactly these roots.

For clarity, the one-parameter Newton-Puiseux argument here can be given directly. Remove repeated factors by dividing the polynomial by its monic greatest common divisor with its derivative over the field of meromorphic germs at zero. The square-free part has nonzero discriminant in that field. In a sufficiently small punctured disk all coefficients are holomorphic and the discriminant has no zeros. There the sets of distinct roots agree, since the square-free part divides the original polynomial and its $d$-th power is divisible by the original polynomial. The simple roots continue locally by the implicit function theorem and around a loop by a permutation of at most $d$ objects. After $w=z^N$ the permutation about zero is trivial by the stated divisibility. Each branch is bounded by the original disk radius, so the singularity at zero is removable.

For positive real $z$, discard any branch whose imaginary part is not identically zero, shrinking the interval as needed by real analyticity. The remaining finite list includes every possible minimizer, by compactness and localization. Its analytic values are pairwise identical or eventually ordered by their first unequal coefficient. Taking the minimum and then the reciprocal is legitimate since $f$ is positive.

If $f$ is constant and the analytic representation holds on the whole parameter circle, use the first nonconstant coefficient of $G$ in $w$. Subtract the preceding scalar polynomial and divide by the corresponding power of $w$. The resulting analytic function has the same minimizers for positive $w$, and the preceding proof applies with the new leading coefficient to find the minimum. Undo these operations before taking the reciprocal. If all coefficients are constant, analyticity and compactness give a scalar function already. This argument concerns the analytic intercept and requires no assertion about arbitrary smooth flat minima.

## Fractional boundary cost at a small scale

There is an exact second-order asymptotic when copies must be small and only the boundary has to be covered. Both the target and the covering disk may be nonsymmetric. This local problem provides test measures for the full covering problem.

### An endpoint test without central symmetry

Let $\Gamma$ be the boundary of a convex disk, with a regular arclength parametrization $\gamma$ and Lipschitz tangent $T$. Let $B$ be a possibly different convex disk and $N$ the norm with unit ball $B-B$. Suppose that for every Euclidean unit vector $u$ there is a support point $p_u$ of $B$ such that
$$
h_B(u)-\langle u,x\rangle\ge c|x-p_u|^2\qquad(x\in B)
$$
with $c>0$ independent of $u$. This holds, for example, for a regular $C^2$ boundary with strictly positive curvature. In that case Taylor expansion along the boundary gives a uniform positive lower bound on the ratio near each supporting point, and compactness and strict convexity give one away from it. The inequality extends from the boundary to the disk by convexity of the squared distance.

For all sufficiently small $r>0$ any translate of either $rB$ or $-rB$ that contains the endpoints of a short arc contains that whole arc. More precisely, choose a length cutoff so that every arc below it has chord of length at least half its length. All portions of $\Gamma$ captured by a single copy lie on such a short arc for sufficiently small $r$, by uniform continuity of the inverse parametrization on the arclength circle and the diameter bound. Use the extreme captured parameters on that arc. For prescribed endpoints $x,y$ on a short arc the least scale for either orientation is exactly $N(y-x)$ whenever this is sufficiently small and positive.

**Proof.** Write $L$ for the arc length and $K$ for the Lipschitz constant of $T$. At fraction $t$ along the arc its distance from $(1-t)x+ty$ is at most $KL^2t(1-t)/2$. This follows by integrating the tangent on both sides of the intermediate parameter and using its Lipschitz bound. In each support direction of a copy containing both endpoints the slack of the chord point is at least
$$
(c/r)t(1-t)|x-y|^2\ge cL^2t(1-t)/(4r).
$$
Indeed the weighted sum of the squared distances to the support point is at least the weighted variance. Reflection preserves the hypothesis. For sufficiently small $r$ the slack dominates the deviation in every direction. Existence of a translate containing the two endpoints is equivalent to $y-x\in r(B-B)$ for either sign. This proves the test.

### Matching a measure with a partition

Assume additionally that $\gamma$ is $C^3$ and $N$ is $C^2$ off zero. Let $C(b)$ be the infimum of the sum of scales, with scales at most $b$, to cover $\Gamma$. For a fractional cover a copy of weight $w\ge0$ contributes $wr$ and the total weight at each point must be at least one. For either ordinary or fractional covers and for either fixed or freely chosen signs,
$$
C(b)=\int_\Gamma n\,ds-b^2\int_\Gamma\frac{a}{n^2}\,ds+o(b^2),
\qquad
n=N(T),\quad a=\frac{D^2N(T)[T',T']}{24}.
$$
In particular $a\ge0$ by convexity.

For an arc $I$ of length $L$ centered at $s$ with chord $v$, Taylor expansion uniformly gives
$$
\int_I n\,ds-N(v)=a(s)L^3+o(L^3).
$$
Indeed the chord divided by length is $T+L^2T''/24+o(L^2)$, whereas the arclength average of $N(T)$ contains the additional Hessian term. Since $n$ is bounded away from zero, an arc enclosed by a copy of scale $r\le b$ satisfies $L=O(b)$ and $L^2\le b^2/n(s)^2+O(b^4)$. These follow by the chord lower bound and the same expansion. Thus the measure of density
$$
n-b^2a/n^2-b^2\epsilon(b)
$$
charges any such arc at most $N(v)\le r$, for a suitable nonnegative $\epsilon(b)\to0$. Indeed the error per unit length in this inequality is uniformly $o(b^2)$ by continuity of $a/n^2$. The density stays positive. Integrating the covering condition gives the lower bound for both costs.

For the upper bound partition the arclength circle successively into arcs of $n\,ds$ mass $b$ and at most one smaller residual arc. The norm of the chord is at most the mass by the triangle inequality. Cover each arc at its chord scale by the endpoint test. On each full arc $L^2=b^2/n(s)^2+O(b^4)$, and the last arc costs at most $O(b^3)$ in the correction term. Summing the uniform expansion and using the Riemann sums proves the upper bound. No covering of the interior by this partition is asserted.

## A cubic separation between ordinary and fractional costs

Retain the endpoint hypothesis. Assume now that the curve and the norm away from zero are smooth. Use arclength for the norm $N$, with period $L$, and write $T=\gamma'$ in this parametrization, so $N(T)=1$. In this section set
$$
a(s)=D^2N(T(s))[T'(s),T'(s)]/24,\qquad a_*=\min_s a(s).
$$
Let $f$ be the continuous periodic extension of $y-y^3$ on $[0,1]$. Then, independently of the choice of signs,
$$
\begin{aligned}
C_{\rm frac}(b)&=L-b^2\int_0^L a(s)\,ds+O(b^4),\\
C_{\rm ord}(b)&=L-b^2\int_0^L a(s)\,ds
+b^3 a_* f(L/b)+O(b^4).
\end{aligned}
$$
For $a_*>0$ this distinguishes the costs to third order on every sequence for which the fractional part of $L/b$ stays away from zero and one.

**Proof.** A short arc of length $\ell$ and center $s$ has chord norm $\ell-a(s)\ell^3+O(\ell^5)$ by symmetric expansion and two differentiations of $N(T)=1$. Any arc intercepted by a copy of scale $r\le b$ has $\ell=O(b)$ and $\ell\le b+O(b^3)$. Thus its chord cost equals
$$
\int_{\rm arc}(1-b^2a)\,ds+b^3a(s) f(\ell/b)+O(b^4\ell).
$$
For $\ell\le b$ this follows from the centered integral estimate. For $\ell>b$ replacing the cubic by its periodic extension costs $O(b^5)$ since $\ell/b=1+O(b^2)$. All estimates are uniform. Since $a,f\ge0$, subtracting a sufficiently large constant times $b^4$ from the density gives the fractional lower bound by integration.

For the fractional upper bound take arcs of length $b$ centered at $M$ equally spaced points and assign each weight $1/\lfloor Mb/L\rfloor$ for large $M$. Every point lies in at least this denominator many arcs. Each arc has chord norm at most $b$ by the triangle inequality and is covered at this scale by the endpoint test. Let $M$ tend to infinity at fixed $b$. Riemann summation and the uniform expansion give the first formula. For the ordinary upper bound use $\lfloor L/b\rfloor$ arcs of length $b$ and center the residual arc at a minimum of $a$, omitting it if empty. The same chord calculation gives the stated upper bound.

For the ordinary lower bound restrict to covers of cost at most $L+O(b^2)$, possible by the construction. The total length of captured arcs is $L+\delta$ with $0\le\delta=O(b^2)$ since $\ell\le r(1+O(b^2))$. Singletons have zero length. The periodic $f$ is subadditive. Indeed on two arguments in $[0,1]$ with fixed sum, the concave sum of their costs takes a minimum at an endpoint of the allowed segment, where one argument is zero or one. Iteration gives $\sum f(\ell/b)\ge f((L+\delta)/b)$, also for a convergent countable sum of lengths by continuity. The latter value differs from $f(L/b)$ by $O(b)$ by Lipschitz continuity. Sum the chord estimate, use $a\ge a_*$ and integrate the positive density over the cover. This proves the lower bound, including the regime of a vanishing residual arc.

## A change of arclength for small copies

Keep the short-arc endpoint hypothesis with target boundary $\Gamma$ and covering disk $B$. The unit ball of the norm $N$ is $B-B$. For clarity, $C_{\rm ord}(b)$ and $C_{\rm frac}(b)$ here are the infima of the sum of scales and the weighted sum of scales, respectively, for covering the boundary alone with positive scales at most $b$. Either sign of a translate may be used, or one common sign may be prescribed. Finite fractional covers suffice for the upper bound. Assume that the curve and the norm off zero are smooth. Parametrize by $N$-arclength of period $L$ and put $T=\gamma'$. Define
$$
\begin{aligned}
a&=D^2N(T)[T',T']/24,\qquad a_*=\min a,\\
c&=DN(T)T^{(4)}/1920+D^2N(T)[T'',T'']/(2\cdot24^2),\\
L_b&=L-b^2\int_0^L a\,ds+b^4\int_0^L(c-2a^2)\,ds .
\end{aligned}
$$
Assume $a_*>0$. Let $f$ denote the continuous periodic extension of $y-y^3$ on $[0,1]$.

**Theorem.** At small caps the two boundary costs satisfy
$$
\begin{aligned}
C_{\rm frac}(b)&=L_b+O(b^6),\\
C_{\rm ord}(b)&=L_b+a_* b^3 f(L_b/b)+O(b^5).
\end{aligned}
$$
The fractional cost has an expansion to every finite order in even powers of $b$. The phase in the second formula uses the corrected length. The error is uniform even as $L_b/b$ crosses an integer.

### A density adapted to the full chord

For a short arc of length $\ell$ centered at $s$ write $r(s,\ell)$ for its chord norm. Its least scale equals this norm by the endpoint test. By Taylor expansion,
$$
r=\ell-a\ell^3+c\ell^5+O(\ell^7).
$$
Indeed the chord divided by $\ell$ is $T+\ell^2T''/24+\ell^4T^{(4)}/1920+O(\ell^6)$, and differentiating $N(T)=1$ twice gives $DN(T)T''=-24a$. For small $\ell$ the chord norm increases with $\ell$. Use the smooth even extension of $r/\ell$ to define a signed odd extension of $r$. Its inverse at $b$ is a smooth odd function $\ell_b(s)=b+a(s)b^3+O(b^5)$, uniformly with the derivatives used below.

Set
$$
w_b=1-b^2 a+b^4(c-2a^2+a''/24)
$$
and denote the integral of this positive density over the arc by $v$. The total integral equals $L_b$. For $\ell=O(b)$,
$$
v=\ell-a b^2\ell+b^4(c-2a^2+a''/24)\ell
-b^2a''\ell^3/24+O(b^6\ell).
$$
At $\ell_b(s)$ the difference $v-r$ is $O(b^7)$, since $\ell_b^2-b^2=2ab^4+O(b^6)$. For each fixed midpoint the quotient $v/r$ is increasing with $\ell$ up to this endpoint. In fact its derivative is $2a\ell+O(b^2\ell+\ell^3)$ uniformly, by smooth even expansion. The positive lower bound on $a$ gives the claim. Thus $v\le(1+O(b^6))r$ on every intercepted arc. Integration against a fractional cover, using zero measure for singletons, gives the fractional lower bound.

In the new arclength every arc of length $b-Cb^7$ has chord norm at most $b$ for a sufficiently large fixed $C$. Indeed at its original midpoint the arc with full chord has new length at least this large, and new length increases with original length. Take arcs of this common new length starting at $M$ equally spaced points in the new arclength. Every point lies on at least $\lfloor M(b-Cb^7)/L_b\rfloor$ such arcs. Give each the reciprocal weight, and take $M$ to infinity. The resulting upper bound $bL_b/(b-Cb^7)$ proves the first formula.

For arbitrary order start with density one. If the integral at $\ell_b(s)$ is $b+e(s)b^{2j+1}+O(b^{2j+3})$, add $-e(s)b^{2j}$ to the density. Its integral changes by $-e(s)b^{2j+1}+O(b^{2j+3})$ by the centered expansion. All coefficients are smooth and periodic and only odd powers occur in the integral. At any fixed truncation the same derivative argument and equally spaced arcs give an error in cost of order $b^{2j+2}$ after this step. This gives asymptotic expansions without asserting convergence.

### A uniform estimate for the last arc

For $0\le r\le b$ we claim
$$
r=v+a(s)b^3 f(v/b)+O\big(b^5 f(v/b)+b^6 v\big).
$$
To check the estimate put $y=v/b$ and invert the centered length integral at fixed $s$. On $0\le y\le2$, the resulting $r/b$ equals $y+b^2a(s)(y-y^3)+b^4 E(s,y,b)$, with $E$ and its first $y$ derivative bounded by smooth Taylor expansion. The remainder vanishes at zero and $E(s,1,b)=O(b^2)$ by the full-chord identity and bounded derivative of $r$ with respect to $v$. Thus $|E|\le C(f(y)+b^2 y)$ for $0\le y\le1$, using the nearer endpoint. For $y>1$ in the claimed range, $y\le1+O(b^6)$, so the periodic replacement is harmless. This proves the estimate.

For the upper bound partition the new circle into arcs of length $b-Cb^7$ and one remainder, centering that remainder at a minimizer of $a$ in the **original** parameter. Such a centered arc exists by strict increase of its new length from zero. Each full arc costs at most $b$. The total length correction for full arcs is $O(b^6)$, and the argument of $f$ for the remainder differs from $L_b/b$ modulo one by $O(b^5)$. Use the upper estimate just proved and Lipschitz continuity of $f$.

For a cover of bounded total cost let $\sum v=L_b+\delta$ with $\delta\ge0$. This sum is bounded by the fractional density estimate. The periodic $f$ is subadditive, since at fixed sum of two arguments in $[0,1]$ concavity places a minimum of the sum of their values at an endpoint, where one argument is integral. Hence the lower cost estimate is
$$
L_b+\delta+(a_*b^3-Cb^5) f((L_b+\delta)/b)-O(b^6).
$$
For small $b$ the multiplier is positive. Restoring the argument $L_b/b$ costs at most $O(b^2)\delta$ by Lipschitz continuity, absorbed by the overlap. This proves the ordinary formula. Neither argument covers interior points automatically.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
