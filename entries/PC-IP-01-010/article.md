# Planar and product bounds for signed coverings

Yang-Guang Yang

## Question

How do reversal and Cartesian products affect the covering cost of a convex disk?

## Result and approach

For the product of $h$ centrally symmetric smooth convex disks, the proposed infimum of the total absolute scale is $2^{h+1}-2$. When all the factors are also strictly convex, each finite cover has strictly larger cost. For the complex bidisk this gives an ordinary cost of six, compared with a fractional cost of four.
The support-line argument explains where smoothness enters. The accompanying signed planar estimates use different geometric hypotheses, including triangular containment and a prescribed cut. Strictness and concentration of the large scales hold even for smooth symmetric factors with flat arcs. The sharp infimum and strict nonattainment extend to products of centrally symmetric nonpolygonal disks with no smoothness hypothesis.

## Scope and attribution

Smooth factors have a unique support line at each boundary point. A circumscribed triangle does not identify the cost for all quadrilaterals.

## Near equality for polydisks

Let $D$ be the Euclidean unit disk, $h\ge1$, $I=2^h-1$, and $W$ the total cost of a finite cover of $D^h$ by translates of copies with scales $0<r_j<1$. For $0<b<1$,

$$
\sum_{r_j\le b}r_j\le\frac{W-2I}{1-2\arcsin(b)/(\pi b)}.
$$

Along a sequence with $W\to2I$, the $2I$ largest scales tend to one and the sum of all others tends to zero. In each coordinate plane the directions of the centers of those large copies have antipodally symmetric limiting multisets, counting multiplicity.

**Proof.** Fix a coordinate and let $A_j$ be the intercepted arc on its unit circle. At every angle at least $I$ copies meet the fiber by the open-semicircle covering number of Section 62 applied to the other $h-1$ coordinates. For $h=1$ this count is one. With normalized arc length $m$,

$$
I\le\sum_j m(A_j)\le\sum_j\arcsin(r_j)/\pi\le W/2 .
$$

Convexity of arcsine gives the small-scale bound. Choose $b>2I/(2I+1)$. Eventually at most $2I$ scales exceed $b$ and their total tends to $2I$. Hence exactly $2I$ do so, each tending to one. Each of their arcs has measure tending to one half in every projection. In particular the projected centers are eventually nonzero.

Pass to a subsequence along which their center directions converge. Each arc is centered at the direction of its projected center. Its indicator converges in integral norm to that of the corresponding open semicircle. The sum of the omitted arc measures tends to zero. The limiting semicircles therefore cover almost every point exactly $I$ times, by the lower bound and equality of integrals. At each endpoint the number of incoming arcs equals the number of outgoing arcs. Their centers differ by a half-turn, proving the assertion. No matching common to all coordinates is asserted.

## Strictness for products with flat arcs

Every finite cover in Theorem 47 has cost strictly greater than $2^{h+1}-2$ even if the smooth centrally symmetric factors have flat sides. For the strict planar length estimate take a smooth symmetric disk $B$ and a copy $z+rB$ with $0<r<1$. The outward normal at every captured point has positive product with $z$. The compact intersection is therefore enclosed by an arc $\Gamma$ whose endpoints $x,y$ are captured and whose total turn is strictly less than $\pi$. The empty and singleton cases are immediate.

Put $q=\|x-y\|_B/2\le r$. The shorter arc $\Gamma$ lies in $(x+y)/2+qB$. This follows from the two-endpoint argument of Section 62 by approximation. Smooth the support function by convolution on the circle and add a Euclidean disk with radius tending to zero. The resulting smooth strictly convex symmetric disks converge by two-sided homothetic inclusions, hence their radial functions and norms converge uniformly on the unit circle. Choose approximating endpoints on the same rays. The shorter arcs are parametrized by the same smaller angular interval because opposite rays cut off half the perimeter. Their half chord norms tend to $q<1$, proving the containment by a limit.

Reflect the arc about its chord midpoint and join the two arcs. The tangent angle on this closed curve is nondecreasing and the two joins have positive turn, each equal to $\pi$ minus the rotation along the original arc. The enclosed convex set is a proper subset of the smooth containing disk. This also holds for a doubled segment. The perimeter formula by integrated widths gives $2\,\mathrm{length}(\Gamma)<q\,\mathrm{per}(B)$. Integrating the fiber count in Section 62 now gives strictness for every finite cover. The upper construction there needs only a unique normal at each point, so the infimum remains unchanged.

**Concentration of scales.** For every fixed $0<b<1$, the fraction of boundary length intercepted by any copy of scale $r\le b$, divided by $r$, has a uniform upper bound $\theta_b<1/2$. For scales away from zero this follows by compactness of relevant centers, upper semicontinuity of captured measure for closed copies, and strictness. For $r\to0$, the chord has length at most $r\,\mathrm{diam}(B)$ and the short arc length divided by chord length tends uniformly to one by uniform continuity of the unit tangent. The perimeter strictly exceeds twice the diameter. Taking the largest $\theta_b$ over the factors gives
$$
\sum_{r_j\le b}r_j\le\frac{W-2I}{1-2\theta_b}.
$$
Thus the same $2I$ large scales carry asymptotically all cost for these smooth products.

**Related counterexamples.** [Schejter](https://arxiv.org/abs/2612.09159) gives a complex body in dimension two whose fractional illumination number exceeds that of the bidisk and constructs counterexamples to the ordinary illumination conjecture in complex dimension at least four. Illumination counts directions, with multiplicity weights in the fractional version. The cost here also depends on the sizes of the covering copies. The product hypotheses in the result above are essential to the argument.

## Sharp cost for products of nonpolygonal symmetric disks

For every $h\ge1$ the infimum is $2^{h+1}-2$ with strict inequality for every finite cover, provided each centrally symmetric factor is not a polygon. No differentiability assumption is needed in this statement.

### A strict length bound in the presence of corners

Let $B$ be any origin-symmetric convex disk in the plane. A translate $z+rB$, $0<r<1$, captures at most $r/2$ of its Euclidean boundary length. Equality requires a parallelogram.

**Proof.** At every captured point all outward unit normals $u$ satisfy $u\cdot z\ge(1-r)h_B(u)>0$. If there are at least two such points, traverse the boundary in normal order, cutting at a support point with normal opposite to $z$. Normal directions at a point form a closed interval in this order, and opposite points have opposite intervals. The first and last captured points $x,y$ delimit an arc $\Gamma$ with total turn strictly less than $\pi$, contained in the open half of this traversal where all normals have positive dot product with $z$. In particular it is the shorter arc, since an arc of half the perimeter has opposite endpoints. Put $q=\|x-y\|_B/2\le r$ and $M=(x+y)/2$. The preceding radial approximation proof uses no regularity of the limit disk for the inclusion $\Gamma\subset M+qB$.

Reflection about $M$ closes the arc to a convex curve. For example, approximate the two endpoints on their rays as before. The doubled arcs bound convex sets for smooth strictly convex approximations and converge to the doubled arc, with the enclosed sets converging to its convex hull. A collinear arc gives a doubled segment. Otherwise the two arcs lie on opposite sides of the chord and give the boundary of that hull. Equivalently the tangent angle is nondecreasing even at the two joins. Integration of widths gives $2\,\mathrm{length}(\Gamma)\le q\,\mathrm{per}(B)$, with equality only if the hull equals $M+qB$, since proper inclusion strictly decreases some open interval of widths.

In the equality case the arc is shared with this homothet. At a regular point in the interior of the arc the two outward normals agree, since the arc has the same oriented traversal. For that normal $u$ we have $(1-q)h_B(u)=u\cdot M$. Every such support line thus passes through $P=M/(1-q)$. If $P$ is exterior there are at most two supporting lines through it, by the two extreme rays from $P$. An interior point has none. If $P$ is on the boundary, a support line through $P$ meeting a second point contains a boundary segment from $P$, again with at most two possible lines. Regular points distinct from $P$ are dense on the arc, since jumps of the tangent angle are countable. Thus the whole arc lies in at most two lines. Its reflection completes the boundary of a two-dimensional centrally symmetric polygon with at most four sides. Necessarily $B$ is a parallelogram.

### Selecting regular normals

Call a direction regular if it supports the disk at some point with a unique normal. For a disk that is not a polygon there are infinitely many regular directions even modulo antipodes. Otherwise density would put the boundary on finitely many support lines. Any finite number may be chosen from an infinite set of these directions so that no normal cone contains two chosen directions, even allowing antipodal changes. Indeed a regular direction can belong to a nontrivial cone only at an endpoint of its exposed face, and there are at most two endpoints. A direction interior to such a cone exposes only the corner and cannot be regular. Each of these cones thus rules out at most its two endpoints among regular directions. This excludes only finitely many directions at each step. The same argument works for any sufficiently large finite pool, since the number excluded per step is bounded by an absolute constant.

### Compressing the exceptional set

The lower bound is strict by integrating the fiber count in Section 62 with the length bound above. That count still works at corners. Given any tuple of unit normals in the remaining factors choose a support point for each. Every copy containing that tuple of points has positive dot product of its displacement with each chosen normal in the corresponding factor. The products of open semicircles therefore cover the normal torus.

For the converse use the covering by $2^{h+1}-1$ products of open semicircles from Rotem, Schejter and Slomka as in Section 62. Remove one product. The compact set missed by the others lies inside that product, so it lies in a product of closed arcs of lengths strictly below $\pi$. If the missed set is empty the construction needs no extra copy. Regard the semicircles as tests on normals. Their endpoints will be called thresholds. Each semicircle is exactly the set of normals pairing strictly negatively with a suitable direction.

Fix an arbitrarily small $\epsilon>0$. In each factor one can find a short open arc $J$ of normals such that all their support points lie in a single ball of radius $\epsilon$ and $J$ contains as many regular directions as needed for the finite selection above. Indeed take a sequence of distinct regular directions converging from one side to $u$. Support points for directions on that side converge uniformly to the endpoint of the exposed face of $u$ maximizing the tangent coordinate toward that side. To see this, write those directions as $u\cos t+w\sin t$ for $t\downarrow0$. Comparison with every point $y$ of the face gives $w\cdot x_t\ge w\cdot y$ for a support point $x_t$, since $u\cdot x_t\le u\cdot y$. Every accumulation point belongs to the face and is consequently the specified endpoint. Take $J$ on this side close enough to the limit.

Independently in each circle choose an open semicircle containing the closed exceptional arc, with endpoints avoiding the thresholds. Take the representatives there modulo antipodes of the finitely many thresholds and of the two endpoints of the exceptional arc. Move them in their order to distinct selected regular directions inside $J$. This is realized by an increasing homeomorphism commuting with antipodes, by piecewise linear interpolation of angles over half a turn and extension. It sends open semicircles to open semicircles and the exceptional arc into $J$. Thus the transformed products miss only tuples in the product of these small arcs.

For a boundary coordinate choose a representative normal from its cone. If the cone contains a transformed threshold, choose that threshold. There can be at most one by the selection and the angular width of the cone. Otherwise choose any normal in it. Every strict test passed by the representative is passed by the whole cone, since crossing or touching a test endpoint would require a threshold different from the chosen representative. For an interior coordinate choose a formal representative outside the small arc, as any direction enters the interior. If none of the product directions illuminates a point, its representatives must all be in the small arcs. Each coordinate is then in the corresponding ball of radius $\epsilon$.

The compact complement of the product of the open balls in the body is therefore illuminated by at most $2^{h+1}-2$ directions. A common sufficiently small step works locally and hence on this compact set by a finite subcover and convexity. The translated interiors can then be contracted slightly while retaining coverage. The product of balls fits into a translate of a copy of scale $O(\epsilon)$ by the inradii of the factors. Taking $\epsilon$ to zero proves the claimed infimum. The following argument removes the smoothness hypothesis for concentration of scales.

## A uniform arc deficit including corners

Let $B$ be a centrally symmetric disk in the plane, centered at zero, other than a parallelogram. Write $P$ for its Euclidean perimeter. For each $0<b<1$ there is $\rho_b<1$ such that the boundary length intercepted by any $z+rB$, $0<r\le b$, is at most $\rho_b rP/2$. This statement includes symmetric polygons other than parallelograms.

**Proof.** Suppose the ratio tends to one. Enclose the intercepted set in the short arc $\Gamma$ with endpoints $x,y$ as above. Write $q=\|x-y\|_B/2\le r$, $M=(x+y)/2$. The arc and its reflection about $M$ bound a convex set inside $M+qB$, counting a segment twice. Consequently $q/r\to1$ and twice the arc length divided by $q$ tends to $P$. Take subsequences of endpoints and scales.

If the limit of $q$ is positive, the limiting arc has length at most $bP/2<P/2$. Use an arclength parametrization to pass to the limit in the containment and doubled perimeter. The equality argument with the shared supports above would make $B$ a parallelogram.

Otherwise the arc shrinks to one point $x_0$. Translate by $-M$ and scale by $1/q$. The resulting arcs have bounded length and lie in $B$. Their subsequential limits consist of at most two segments with a common endpoint. Here are details to include accumulation of corners. Parametrize the original boundary counterclockwise by arclength on a neighborhood of $x_0$. Its unit tangent exists almost everywhere and admits one-sided limits at the parameter of $x_0$, by monotonicity of the tangent angle. On either open side the tangent differs almost everywhere from the corresponding limiting vector by $o(1)$ uniformly as the neighborhood shrinks. Split each arc at $x_0$ if it contains that point. After division by $q$ pass to limits of the two lengths, allowing a missing part to have length zero. Integration of the tangent on each piece bounds the distance from its straight parametrization by $o(1)$ times its bounded rescaled length. This proves the claimed convergence.

The convex hull of the limit and its negative has at most four vertices, since the two arc endpoints were opposite after centering. It lies in $B$ and has perimeter $P$ by continuity of the width integral under Hausdorff convergence. Equality forces the hull to be $B$ itself, again impossible. This excludes both limits and proves the uniform estimate.

**Consequence for products.** For the $h$ nonpolygonal symmetric factors take the largest $\rho_b$ among them. As in the circle calculation, every fiber over a point of the first boundary requires $I=2^h-1$ copies by the normal tests in the remaining factors. Integrating the count over normalized boundary length and using the uniform deficit gives
$$
\sum_{r_j\le b}r_j\le (W-2I)/(1-\rho_b).
$$
In particular along any sequence of finite covers with $W\to2I$, the largest $2I$ scales tend to one and the remaining scales sum to zero. Indeed take $b>2I/(2I+1)$ so at most $2I$ scales can exceed $b$ eventually. Their sum tends to $2I$ and each is at most one. This argument requires no smoothness and makes no assertion about a simultaneous pairing of the limiting centers.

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

## Exact local reversal for nonsymmetric disks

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

It follows that for all sufficiently small scale caps, a family covering just the boundary can be changed to either common sign without increasing any scale or losing any captured point. Apply the endpoint test to each nonempty intercepted set, using an arbitrary translate through a singleton if necessary. This preserves pointwise fractional requirements as well. The assertion concerns the trace on the boundary.

### A two-body curvature formula

Under the additional assumptions that $\gamma$ is $C^3$ and $N$ is continuously differentiable off zero, let $P$ denote the perimeter of the target. Put
$$
a=\min_s N(T(s)),\qquad
K_*=\max_{s:\,N(T(s))=a}|T'(s)|.
$$
For translates of either sign define $R(b)$ by the same twice-intercepted-length ratio as above, with scale at most $b$. Then the two signs give exactly the same function for sufficiently small $b$, and
$$
R(b)=\frac{2}{Pa}\left(1+\frac{K_*^2}{24a^2}b^2+o(b^2)\right).
$$
For the target $B$ itself, $1/a$ is its Euclidean diameter since every tangent direction occurs and the maximum radius of $B-B$ is that diameter.

**Proof.** By the endpoint test one can optimize over short arcs with chord norm at most $b$, using their full lengths and their exact chord scales. Uniformly for length $L$ and midpoint $s$, the chord $v$ satisfies
$$
N(v)/L=N(T(s))+L^2 DN(T(s))T''(s)/24+o(L^2).
$$
At a minimizing tangent the derivative of $N$ on the Euclidean circle is zero since the tangent map covers that circle. Homogeneity gives gradient $aT$. Therefore the coefficient is $-a|T'|^2/24$. Every candidate has $L\le b/a+O(b^3)$. For arcs within $o(b^2)$ of the supremum any limiting midpoint minimizes $N(T)$, by the leading term and compactness. Continuity of the quadratic coefficient gives the upper estimate. For the lower estimate fix a minimizing midpoint attaining $K_*$ and choose length with $N(v)=b$ by continuity and the positive derivative at zero. This gives $L=b/a+O(b^3)$ and the claimed expansion. For a symmetric disk used on itself $a=1/(2R)$, giving the previous coefficient.

## Fourth order and displacement of the maximizing arc

Assume further that the curve and the norm off zero are smooth. Write $n(s)=N(T(s))$ in Euclidean arclength. Suppose its global minima $s_i$ are nondegenerate and $|T'(s_i)|>0$. They are isolated and finite by compactness. Set
$$
\begin{aligned}
c&=DN(T)T''/24,\\
d&=DN(T)T^{(4)}/1920+D^2N(T)[T'',T'']/(2\cdot24^2),\\
A&=c/n^2,\qquad B=d/n^4-2c^2/n^5 .
\end{aligned}
$$
Put $A_*=\min_i A(s_i)$ and
$$
B_*=\min_{i:\,A(s_i)=A_*}
\left(B(s_i)-\frac{A'(s_i)^2}{2n''(s_i)}\right).
$$
Then
$$
\frac{2}{P R(b)}=a+b^2 A_*+b^4 B_*+O(b^6).
$$
Each winning arc has midpoint $s_i-b^2 A'(s_i)/n''(s_i)+O(b^4)$ for an index attaining both successive minima and has chord norm $b$.

**Proof.** Divide the chord by its length parameter $\ell$ before taking its norm. The resulting smooth even function of $\ell$ equals $n+c\ell^2+d\ell^4+O(\ell^6)$ uniformly, also after up to two derivatives in $s$. At each $s_i$ we have $c=-a|T'|^2/24<0$. In fixed small neighborhoods the function therefore strictly decreases with positive small $\ell$, while the chord norm strictly increases. Outside them a uniform gap in $n$ excludes optimality. Thus the constraint is active and the endpoint test identifies the optimized ratio with the reciprocal of the minimum of this function times $2/P$.

The implicit equation for the length has solution $\ell=b/n-c b^3/n^4+O(b^5)$ with the same derivative control. Substitution gives $n+b^2 A+b^4 B+O(b^6)$. Strict local convexity and the implicit function theorem at each minimizing site give the displacement stated above. Taylor expansion at this displacement subtracts $A'^2/(2n'')$ at order four. Comparing finitely many branches proves the formula without requiring a unique minimizing direction.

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
