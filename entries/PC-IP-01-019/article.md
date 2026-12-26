# Lee–Yang zeros along cyclic graph covers

Yang-Guang Yang

## Question

What can the trace formula for a split-vertex Ising cell tell us about the first zero and the other passbands?

## Result and approach

Let $M(t)$ be the two-terminal transfer matrix of the split cell at imaginary field $t$, with the split vertex field divided equally between the terminals. In a passband use $f(t)=\operatorname{tr}M(t)/(2\sqrt{\det M(t)})$. For a cyclic cover of $k$ cells the first band has zeros
$$
t_{k,j}=f_1^{-1}\!\left(\cos\frac{(2j-1)\pi}{2k}\right),\qquad 1\le j\le k.
$$
The trace of the matrix power gives the cosine equation. To identify the first positive zero one must also control the sign of the determinant, the first band edge and invertibility on that band. These points are treated in the proof. The minimum field weight of a terminal path controls phase variation on every open band. Real gaps contribute a positive Poisson integral to the phase derivative on each band.

## Scope and attribution

Watanabe proved monotonicity for this cyclic construction. The weak-edge proof also gives a finite sufficient test using small selections of lifts. The general first-zero conjecture for arbitrary covers remains open here.

## Recovering a cover from one band

**Proposition.** Fix the split cell and field direction of Theorem 73. Join the outgoing terminals to the incoming terminals by a permutation of $N$ cells. The multiset of first-band zeros determines its cycle type. For $1\le m\le N$ let $b_m$ be the multiplicity of $f_1^{-1}(\cos(\pi/(2m)))$ in this multiset. If $a_k$ counts cycles of length $k$, then

$$
b_m=\sum_{\substack{r\ge1,\ r\ \mathrm{odd}\\ mr\le N}}a_{mr},\qquad
a_m=\sum_{\substack{r\ge1,\ r\ \mathrm{odd}\\ mr\le N}}\mu(r)b_{mr},
$$

where $\mu$ denotes the arithmetic Möbius function. The total first-band multiplicity gives $N$ even if it was initially unknown.

**Proof.** Partition functions multiply over components. A cycle of length $k$ contributes at that point precisely when $(2j-1)/k=1/m$ for an integer $1\le j\le k$. Equivalently $k/m$ is an odd positive integer. The contribution has multiplicity one by regularity inside the band. This proves the first formula. Substitute it into the second and use $\sum_{d\mid s}\mu(d)=0$ for odd $s>1$, with value one for $s=1$. Each cycle contributes its length to the total.

**Separation.** Write $L=\max|f'|$ on the closed first band. Distinct permissible angles in $[\pi/(2N),\pi-\pi/(2N)]$ differ by at least $\pi/(2N^2)$ by cross multiplication. The sine there is at least $1/N$. The mean value theorem applied to cosine and then to $f$ gives separation at least $\pi/(2LN^3)$ in field. Errors below half this bound allow nearest-point recovery given exact candidate positions and retained multiplicities. General lifts can involve several unrelated permutations.

## A path bound on the width of every band

For the split cell of Theorem 73 let $b$ be the minimum total field weight of a path joining its two terminals, counting the two assigned terminal weights. On each open band,
$$
\left|\frac{d}{dt}\arccos f(t)\right|\ge b .
$$
In particular when $b>0$ the band length is at most $\pi/b$ and consecutive zeros of a $k$-cycle within that band are at most $\pi/(kb)$ apart. For uniform unit weights $b$ is the minimum number of edges of a terminal path.

**Proof.** Write $T=\operatorname{tr} M$, $D=\det M$ and $u=D/T^2$ in the open upper half-plane. The Lee–Yang property in Theorem 73 gives $T\ne0$ there. In fact $u$ omits the entire real ray $[1/4,\infty)$. The ratios $\operatorname{tr}(M^k)/T^k$ are polynomials in $u$ by the two-term recurrence. They vanish at the values $1/(4\cos^2\theta)$ for $\theta=(2j-1)\pi/(2k)$ with nonzero cosine. This follows by using eigenvalues $e^{\pm i\theta}/(2\cos\theta)$ of sum one. These forbidden values are dense on the ray. The open mapping theorem proves omission since $u$ cannot be constant on the ray, as its continuation to zero is less than $1/4$.

Consequently
$$
R=\frac{1-\sqrt{1-4u}}{1+\sqrt{1-4u}}
$$
is analytic with $|R|<1$, using the square root with positive real part. For complex parameter $t+iy$ with $y$ large we have $|T|\ge c e^{Ly}$ uniformly in $t$, where $L$ is the sum of cell weights. All configurations of maximal growth have the same phase and positive real coefficients after that phase is removed. Every other term has a strictly smaller growth rate.

In the two products defining $D$, consider ordered pairs of configurations with first terminal spins fixed to $(+,-)$ and second terminal spins either $(+,-)$ or $(-,+)$. When the component of disagreement containing the second terminal omits the first, swap the two spins throughout that component. The edge factors are preserved in product because across its boundary the external spins agree. The field factors are preserved as well and the determinant sign changes. The surviving pairs must disagree along a terminal path. At a disagreement site the two field exponents cancel. Hence $|D|\le C e^{2(L-b)y}$. For $b>0$ the analytic function $R$ therefore satisfies $|R(t+iy)|\le C' e^{-2by}$ for large $y$.

The function $e^{-2ibz}R(z)$ is bounded throughout the upper half-plane and has modulus at most $e^{2b\epsilon}$ at height $\epsilon>0$. Apply the three-lines theorem on the horizontal strip between heights $\epsilon$ and $Y$, then send $Y$ to infinity and $\epsilon$ to zero. We obtain $|R(t+iy)|\le e^{-2by}$. For $b=0$ the same bound already holds.

At a real band interior point, the two eigenvalues of $M$ are distinct and nonzero, with phases $\pm\arccos f$. The function $R$ is locally the ratio of those eigenvalues in one order and continues analytically across the boundary, including a trace zero. Its boundary modulus is one. Differentiating $\log|R|$ from above and using the Cauchy–Riemann equations gives $(\arg R)'\ge2b$. The boundary argument is locally $\pm2\arccos f$ modulo $2\pi$. This proves the derivative bound and the spacing consequences. The argument uses one transfer matrix and does not assert a spacing rule for arbitrary graph lifts.

## A strictly positive contribution from gaps

Let $G$ consist of real points at which $D>0$ and $|f|>1$. At every open band point $t$ the preceding phase bound strengthens to
$$
\left|(\arccos f)'(t)\right|
\ge b+\frac1\pi\int_G\frac{\operatorname{arcosh}|f(w)|}{(t-w)^2}\,dw>b .
$$
Here $\operatorname{arcosh}$ denotes the nonnegative real inverse. There is a gap about zero by the positive determinant and strictly separated eigenvalues there under the split-cell hypotheses.

**Proof.** On $G$ the quotient of eigenvalues of smaller to larger modulus has modulus $\exp(-2\operatorname{arcosh}|f|)$. Thus the analytic function $F(z)=e^{-2ibz}R(z)$ bounded by one above has that boundary modulus on $G$. Take a continuous nonnegative function $g$ of compact support in $G$ bounded by $\operatorname{arcosh}|f|$ there and zero elsewhere. Let $P[g]$ be its upper half-plane Poisson integral. On the boundary the upper limit of $\log|F|+2P[g]$ is at most zero. This subharmonic function has upper limit at most zero also at infinity because $P[g]$ tends to zero uniformly there. The maximum principle on large half-disks gives
$$
\log |R(t+iy)|\le -2by-\frac{2y}{\pi}
\int_{\mathbb R}\frac{g(w)}{(t-w)^2+y^2}\,dw .
$$
At the interior band point divide by $y$ and take $y\downarrow0$. The analytic continuation and argument derivative used above now give the claimed inequality with $g$. Increasing continuous cutoffs exhausting $G$ and truncating the integrand give the result by monotone convergence. In particular the integral is finite at each such $t$. Positivity on a nonempty interval gives strictness even if $b=0$.

## Relation to other covering results

[Watanabe](https://arxiv.org/abs/2612.02542) supplies the general conjecture and the cyclic comparison. [Scott Schubr, edition 2](https://research.luminaryoddities.org/LO-2026-0437/v/2) reports a separate calculation for three-sheeted covers of the complete bipartite graph on parts of sizes three and four, including a five-parameter family of couplings. That calculation concerns the first zero under coupling restrictions. Our gap integral concerns an individual split-cell transfer matrix. Neither argument here imports that computation as an unrestricted covering theorem.

## An exact identity for the band derivative

For a split cell with strictly positive couplings on its edges and nonnegative field weights as above, let $Z$ be the multiset of upper half-plane zeros of $D$. At real points of regular boundary value put $g(w)=-\log|R(w+i0)|/2$, using any values on the exceptional discrete set. Then on every open band
$$
\left|(\arccos f)'(t)\right|=
b+\sum_{\zeta\in Z}\frac{\operatorname{Im}\zeta}{|t-\zeta|^2}
+\frac1\pi\int_{\mathbb R}\frac{g(w)}{(t-w)^2}\,dw .
$$
The sum and integral are nonnegative and finite there. The gaps considered earlier form only part of this boundary description. Zeros in the upper half-plane give a separate contribution. Edges of coupling zero, if present, must first be removed when computing the path minimum. The two terminals must remain connected.

**The leading exponent.** In the paired expansion of $D$ fix the set $U$ of disagreement sites, including both terminals. On an edge crossing its boundary the spin products cancel. On the remaining edges the pair interaction doubles. On $U$ the residual sign is the product of the two terminal spins in the first configuration, whose first terminal spin is fixed positive. Summing the orientations in $U$ therefore gives half the unnormalized two-point function for the zero-field Ising model induced on $U$ with doubled couplings. This is nonnegative and is strictly positive precisely when $U$ connects the terminals. To see this, expand each edge factor as $\cosh(2J)(1+\sigma_i\sigma_j\tanh(2J))$. The surviving subsets have odd degrees at the terminals and even degrees elsewhere. Such a subset exists exactly when there is a path.

The agreeing spins on the complement give a finite exponential sum with positive coefficients and largest vertical growth exponent $2\sum_{i\notin U}w_i$, writing $w_i$ for the site weights. Thus $D$ has largest exponent $2(L-b)$ with strictly positive coefficient. Nonnegative weights and a minimum-weight path give equality. The trace has leading exponent $L$ with positive coefficient. Factoring out these exponentials gives nonzero leading coefficients uniformly on horizontal lines at sufficiently large height. In particular $Z$ has bounded height and
$$
-\log|R(iy)|=2by+O(1)\qquad(y\to\infty).
$$
For $b>0$ use $R\sim D/T^2$ there. For $b=0$ the ratio $D/T^2$ has a positive limit at most $1/4$ along this axis, by positivity of the transfer entries and the discriminant formula for a real positive two by two matrix. Hence $R$ stays bounded away from zero.

**Removing the zeros.** The number of zeros of $D$ in a disk of radius $s\ge1$ is $O(1+s)$ by Jensen's formula at zero with radius $2s$, since $D(0)>0$ and $D$ is a finite exponential sum. The zeros of $R$ above the axis are precisely $Z$ with multiplicity because $T$ is nonzero there. Put
$$
G_\zeta(z)=\log\left|\frac{z-\bar\zeta}{z-\zeta}\right|,
\qquad H(z)=-\log|R(z)|-\sum_{\zeta\in Z}G_\zeta(z).
$$
The tail converges locally uniformly up to the real axis by bounded height and the zero count, using
$$
G_\zeta(z)=\tfrac12\log(1+4\operatorname{Im}z\operatorname{Im}\zeta/|z-\zeta|^2).
$$
At the zeros the singularities cancel. The harmonic function $H$ is nonnegative. For any finite selection divide $R$ by the corresponding half-plane Blaschke factors. The quotient still has modulus at most one by the maximum principle, as each factor has boundary modulus one and tends uniformly to one at infinity. Pass to the limit. Also $\sum G_\zeta(iy)=O(1)$ at large height. For $|\zeta|\le2y$ use $O(1/y)$ per zero, and on successive dyadic annuli outside use $O(y/|\zeta|^2)$.

**Boundary representation.** A positive harmonic function on the half-plane has the representation
$$
H(x+iy)=a y+\frac{y}{\pi}\int_{\mathbb R}\frac{d\mu(w)}{(x-w)^2+y^2},
\qquad a\ge0,\quad \int\frac{d\mu(w)}{1+w^2}<\infty .
$$
For completeness map to the disk by $(z-i)/(z+i)$. The measures with densities given by concentric radial restrictions against normalized angular measure have fixed mass $H(i)$ by the mean value property. A weak limit as the radii increase to one represents the function by the Poisson formula on the smaller disks. The mass at the image of infinity gives $a y$, and the other Poisson kernels become $y(1+w^2)/|z-w|^2$, which gives the stated normalization. Dividing at $iy$ by $y$ and using dominated convergence yields $a=2b$.

Away from the discrete zeros of $D,T,T^2-4D$, the algebraic eigenvalue quotient extends from above with nonzero continuous values. The Green terms vanish at the boundary, so the density of $\mu$ on each such interval is $2g$. This follows by integrating against continuous tests of compact support there and using the Poisson approximate identity, with the far tail controlled by the weighted integrability of $\mu$. There are no remaining atoms. Indeed near each exceptional $w$ the quotient of the two eigenvalues is a quotient of convergent series in $\sqrt{z-w}$ with finite leading orders. Neither series is identically zero since $D(0)>0$. Thus $0\le H(w+iy)\le-\log|R(w+iy)|=O(1+|\log y|)$, whereas an atom would grow as $1/y$. A measure on a discrete set has only atoms.

Now divide $-\log|R(t+iy)|$ by $2y$ and take $y\downarrow0$. On the band the boundary density vanishes on a neighborhood, and the tail estimates for the Green terms permit passage to the limit there. Each Green term contributes $\operatorname{Im}\zeta/|t-\zeta|^2$. The left side tends to the absolute phase derivative by the same local analytic continuation as in the band bound. This proves the identity.

## A uniform improvement on the path bound

For each fixed split cell under the preceding hypotheses there is a constant $\gamma>0$, independent of the band, its location and the cycle length, such that
$$
|(\arccos f)'(t)|\ge b+\gamma
$$
at every open band point. No commensurability of the field weights is required. In particular the widths are uniformly at most $\pi/(b+\gamma)$, including when the lightest terminal path has weight zero. Within a band the spacings of consecutive zeros of a $k$-cycle are at most $\pi/(k(b+\gamma))$.

**Proof.** Collect the finitely many frequencies occurring in $T,D$ and let $p(t)$ be their vector of unit complex phases. The closure $G$ of its real orbit is a compact subgroup of a finite torus. Both $T$ and $D$ are continuous functions on $G$, real there by continuity from the orbit. At the identity, $D>0$ and $|f|>1$. Take a neighborhood $U$ of the identity on which $D>0$ and $\operatorname{arcosh}|f|\ge\eta>0$. Choose an open neighborhood $V$ and $\epsilon>0$ such that $Vp([-\epsilon,\epsilon])\subset U$. The translates $p(t_j)V$ with real $t_j$ cover $G$ by density, and a finite subcover suffices. Set $L=1+\epsilon+\max_j|t_j|$ for this subcover.

For any real $t$, some $p(t-t_j)$ belongs to $V$. Thus an interval of length $2\epsilon$ inside $[t-L,t+L]$ lies entirely in the gap set and carries density at least $\eta$. At an open band point the gap integral is at least $2\epsilon\eta/(\pi L^2)$. This is a permissible $\gamma$. On each connected band the derivative cannot change sign. The phase has range of length at most $\pi$, and consecutive zero phases differ by $\pi/k$, proving both consequences.

## Stable recovery from central zeros

For a known total size $N$, the cycle type can be recovered from field errors of order $N^{-2}$. Multiplicity information is still required, but only neighborhoods of central angles need to be counted. This avoids the small sine at the first angle. In the notation of the first-band recovery argument, it suffices that the error of each reported first-band zero is strictly less than
$$
\frac{1}{8 L N^2}.
$$
Here $L$ bounds $|f'|$ on the closed first band and the first-band observations must be supplied separately, with no missing or spurious zeros.

**Proof.** For each $m\le N$ take the numerator $a_m=1$ for $m=1$, $m-1$ for even $m$, and $m-2$ for odd $m\ge3$. It is odd, coprime to $m$, and the angle $\theta_m=\pi a_m/(2m)$ lies in $[\pi/6,\pi/2]$. A cycle of length $k$ contributes at this angle exactly when $k/m$ is an odd integer. Indeed the zero equation requires $ka_m/m$ to be an odd integer between one and $2k-1$. Thus counting at these angles gives the same divisor sums as at the first angles.

Every distinct angle $\phi$ from any cycle of size at most $N$ has $|\phi-\theta_m|\ge\pi/(2N^2)$. On $[0,\pi]$, concavity of the sine gives
$$
|\cos\phi-\cos\theta_m|\ge
\tfrac12|\phi-\theta_m|(\sin\phi+\sin\theta_m)
\ge\tfrac14|\phi-\theta_m| .
$$
The field separation is therefore at least $\pi/(8 L N^2)$. Counts within the displayed error radius around each exact candidate field distinguish the corresponding multiplicity from every other zero, because twice that radius is less than the separation. Use the same odd-divisor inversion. No angle needs to be recovered numerically from a noisy datum. The argument controls errors for this reconstruction and does not assert an optimal noise scale.

## The optimal order of the recovery error

There is a stronger global reconstruction than separate identification of candidate zeros. Under the same fixed-cell hypotheses the worst-case radius for recovering the cycle type from the complete first band, including multiplicities, has order $N^{-1}$. More precisely, arbitrary matched field errors with sum of absolute values less than $1/(16L)$ suffice. In particular each of the $N$ errors may be strictly less than $1/(16LN)$. The matching of observed to exact zeros need not be provided.

**Recovery.** Clamp each observation to the closed first band and apply $f$. This does not increase field errors before the application of $f$, and the resulting errors in the cosine coordinates have sum less than $1/16$. Put $T_j(\cos\theta)=\cos(j\theta)$. The sum of $T_{2m}$ over a cycle of length $k$ is zero unless $k$ divides $m$, in which case it is $k(-1)^{m/k}$. This is a geometric sum on the odd half-grid. Thus the aggregate moment of order $2m$ has contribution $-m a_m$ from cycles of length $m$, and all other contributing lengths are smaller.

For $m=1$ use $T_2$, whose derivative has magnitude at most four. For $m\ge2$ use instead the polynomial
$$
Q_m(z)=(1-z^2)T_{2m-2}(z)
=\tfrac12T_{2m-2}(z)-\tfrac14T_{2m}(z)-\tfrac14T_{2m-4}(z).
$$
Its derivative has magnitude at most $2+(2m-2)=2m$ by the angular formula for the derivative of $T_j$, with endpoints included by continuity. The factor $1-z^2$ is essential for this linear bound. After subtracting the known contributions from shorter cycles, the exact sum is $ma_m/4$. For $m=2$ include the known contribution from $T_0$ using the total size $N$. The error is strictly below $m/8$. Rounding to the nearest multiple of $m/4$ therefore recovers the correct count. The first step has error below $1/4$ and uses ordinary integer rounding. Induction gives every count without propagation of numerical errors in earlier moments. These bounds concern errors of the supplied observations, with subsequent arithmetic exact or performed to sufficient additional accuracy inside the strict margins.

**Converse.** For $N=2k$ compare a single cycle of length $2k$ with two cycles of length $k$. In angular order both members of each successive pair of the finer grid are exactly $\pi/(4k)$ from the corresponding repeated coarse value. The inverse field map has Lipschitz constant at most $1/(b+\gamma)$ by the uniform improvement above. Thus the two sorted field lists have coordinatewise distance at most $\pi/(4k(b+\gamma))$. Their coordinatewise midpoint is admissible data for both at half that error. For $N=2k+1$ add a common cycle of length one, matching its zero exactly. This proves that the uniform order cannot be improved and that the sufficient total absolute error also has the correct order. Multiplicity means repeated observations in the multiset. No component labels are used.

## Exact angular separation from a connected cover

Measure errors in phase $\theta=\arccos f$ on the first band, retaining all multiplicities. For $N\ge2$ let $d_N$ be the least possible maximum matched angular distance from the list of a single $N$-cycle to the list of any disconnected permutation of the same size. If $N$ is a power of two then $d_N=\pi/(2N)$. Otherwise let $p$ be the least odd prime divisor of $N$. Then
$$
d_N=\frac{\pi}{N}\cdot\frac{p-1}{2(p+1)} .
$$
For every $N$ divisible by three the unique closest disconnected cycle type is $(N/3,2N/3)$. Thus the worst-case radius for testing connectedness, with a strict error threshold in angular coordinates, is exactly $d_N/2$ in these families. These constants use the phase metric. A change to field coordinates is generally nonlinear.

**Proof.** Divide angles by $\pi$. A cycle of size $k$ gives the grid of half-integers divided by $k$. Write $k/N=q/r$ in lowest terms. After multiplication by $N$ the residues of this grid modulo one consist of $q$ equally spaced points. If $r$ is even one is zero, so some point has distance $1/2$ from the nearest half-integer. If $r$ is odd the residues are exactly $(2j+1)/(2q)$ for $0\le j<q$, and the largest nearest distance is $(q-1)/(2q)$. The nearest half-integer can be chosen inside the target list in every case.

Suppose the distance after rescaling is strictly less than $1/2$. Then every $r$ is odd. Also no two component lengths have the same exponent of two in their prime factorization. Otherwise their grids share the point $1/(2\gcd(k,l))$, which cannot be matched twice within this radius. Because each denominator is odd, the numerators $q$ also have distinct exponents of two. Each denominator divides $N$ and is larger than one. This is impossible for a power of two. Splitting it in halves attains $1/2$.

For every other $N$, some component must have length $k>N/2$. Indeed the smallest grid point must fall strictly inside $(0,1/N)$ to match $1/(2N)$ at the stipulated radius, so $1/(2k)<1/N$ for that component. Its reduced denominator is an odd divisor $r\ge p$. Thus $q\ge(r+1)/2\ge(p+1)/2$ and its largest nearest distance is at least $(p-1)/(2(p+1))$. Equality forces $q=(p+1)/2$ and $r=p$, so every minimizer has the same largest part. For $p=3$ every other numerator is at most two. The large component already has numerator two, so the distinct exponents of two allow only one other component. Its fraction is $1/3$. For $p=7$ uniqueness can fail. For example at $N=7$ the lists $(4,3)$ and $(4,2,1)$ both attain the bound.

To attain the bound take the two lengths $N(p-1)/(2p)$ and $N(p+1)/(2p)$. For each interval boundary $m/N$ the two counts below it sum to $m$. Indeed they are obtained by rounding two numbers with sum $m$ to the nearest integers, with no ties since the reduced denominator is odd. Thus each interval contains exactly one point, which can be matched to its midpoint. The larger numerator yields the stated separation. The triangle inequality proves uniqueness of the decision below half the separation, and coordinatewise midpoints of a closest matched pair show ambiguity at that radius.

In all cases the rescaled distance is at least $1/4$, since all numerators would otherwise equal one. Using instead the upper Lipschitz bound $1/(b+\gamma)$ of the inverse phase map, the split into thirds improves the field converse for $3\mid N$ to indistinguishability at maximum error $\pi/(8N(b+\gamma))$.

### Which disconnected types minimize the distance?

If $N$ has least odd prime divisor $p$, the two-part split above is the only minimizing type with one exception. For a Mersenne prime $p=2^a-1$ with $a\ge3$ there is exactly one additional type, with lengths
$$
\frac Np(2^{a-1},2^{a-2},\ldots,2,1).
$$
Here types are unordered. The occupied intervals below are rational Beatty sets. The binary density pattern is classical in Fraenkel's partition problem. See [Graham and O'Bryant](https://arxiv.org/abs/math/0407306) and the proof reported by [Tan and Zhang](https://arxiv.org/abs/2609.01570). Our matching assumption fixes the shifts and determines a largest component. The elementary proof here uses those extra restrictions and does not require the general partition theorem.

Scale again by $N/\pi$ and label the unit intervals by their left endpoints, starting at zero. At the optimum the distance is less than one half, so each interval contains exactly one point, in its interior. A fraction $q/r$ occupies the intervals
$$
\left\lfloor\frac{(2j+1)r}{2q}\right\rfloor,\qquad 0\le j<q,
$$
repeated with period $r$. Every $q\le(p+1)/2$. The largest part, already determined, occupies exactly the even labels in the first block of $p$ intervals, repeating that pattern in each block.

In fact all denominators equal $p$. Each $r$ must be divisible by $p$, since otherwise any one of its occupied intervals, repeated with period $r$, visits every residue modulo $p$ within the $N$ intervals. This would meet the largest part. If $r>p$ then $r\ge p^2$ and the first point is at least $p^2/(p+1)>(p+1)/2$. Remove all components with denominator $p$. Their union is periodic with period $p$ and symmetric under reflection within each block. Any uncovered label in the first block therefore leaves one at or before $(p-1)/2$. No remaining first point can reach such an early interval. Hence there are no remaining components.

Now the first free label is $t-1$ with $t=2$, and the free labels are all those congruent to $t-1$ modulo $t$ in the block. Inductively $t$ is a power of two dividing $p+1$. Choose the component occupying the first free label. For its numerator $q$,
$$
2t-2<p/q<2t .
$$
Here and below the inequalities are strict since $p$ is odd. If $q=1$, symmetry gives $p+1=2t$ and there is only one free label. Otherwise the consecutive gaps of this component are either the floor or the ceiling of $p/q$. They are multiples of $t$, so all equal a common value $b$. The distance from the first to the last label gives
$$
b(q-1)=p+1-2t .
$$
At $t=2$, $b$ is two or four. A gap of two fills all the odd labels and gives the two-part split. For $t\ge4$ the only possible multiple is $2t$. Whenever $b=2t$ we have $p+1=2tq$ and the free labels that remain are exactly those congruent to $2t-1$ modulo $2t$. This doubles $t$. Termination at a singleton forces $p+1$ to be a power of two unless the two-part split was already obtained.

Conversely, whenever $2t$ divides $p+1$, the component $q=(p+1)/(2t)$ hits precisely the labels $(2j+1)t-1$ for $0\le j<q$. This follows by taking the floor in the displayed grid. Starting at $t=1$ gives the claimed additional partition of the block. Its largest numerator is $(p+1)/2$, so it attains the bound. At $p=3$ the two descriptions coincide.

For a power of two the distance is one half in scaled units. A disconnected type $(k_i)$ attains it exactly when
$$
\sum_i\left\lfloor m k_i/N+1/2\right\rfloor\ge m
\qquad(1\le m\le N).
$$
Indeed the left side counts points at or below $m$. Thus the $m$-th point in sorted order is at most $m$ and, by reflection, at least $m-1$. These two inequalities are exactly the ordered matching condition. Ordered matching is optimal because uncrossing a pair cannot increase its maximum error.

## Field separation for repeated component patterns

Let $g$ be the map from the phase to the field coordinate on the fixed first band. Suppose it is continuously differentiable on the closed interval $[0,\pi]$. Fix a disconnected pattern of $p$ sheets and enlarge every cycle length by the same integer $m$, so $N=mp$. Let $D_p$ be its maximum matched discrepancy from the single cycle in units of $\pi/p$. Write $d^{\rm field}_{N}$ for the distance of these two particular lists in the field metric. Then
$$
\frac{\pi D_p}{N}\big(\|g'\|_\infty-\omega_{g'}(\pi/m)\big)
\le d^{\rm field}_{N}\le\frac{\pi D_p}{N}\|g'\|_\infty ,
$$
where $\omega$ is the modulus of continuity. This gives the leading constant for every fixed pattern, including all minimizing patterns at a fixed least odd prime divisor.

**Proof.** Split the phase interval into $m$ blocks of length $\pi/m$. In each block the grid of each enlarged component is an affine copy of its original centered grid. The same holds for the connected comparison. Thus the sorted matching repeats with discrepancies scaled by $1/m$. Monotonicity of the field map and uncrossing give the same matching in the field metric. In the block containing a maximizer of $|g'|$, take a pair of maximum angular discrepancy and apply the mean value theorem. The upper bound follows directly from the same theorem. For the closest pair of lists in any fixed finite family of repeated patterns this proves convergence of the scaled distance to $\pi\|g'\|_\infty$ times the smallest $D_p$. The bounds do not allow a uniform replacement of an arbitrary growing pattern by a fixed one.

## A lattice correction for the field distance

In the fixed-pattern setting normalize the reference block to length one. Write $(u_i,v_i)$ for the matched positions there, $D=\max_i|u_i-v_i|=D_p/p>0$ and $\mathcal C$ for the set of midpoints $(u_i+v_i)/2$ attaining this maximum. Put $h=\pi/m$. Suppose $l=|g'|$ has a unique maximum $L>0$ at an interior point $\theta_*$, is three times continuously differentiable near it, and $l''(\theta_*)<0$. Then, with
$$
r_m=\min_{c\in\mathcal C}\operatorname{dist}(\theta_*/h-c,\mathbb Z),
$$
the matching distance is
$$
d_N^{\rm field}=hD L+
\frac{h^3 D}2 l''(\theta_*)\left(r_m^2+\frac{D^2}{12}\right)+O(h^4).
$$
The finite set of active centers permits ties and changes of nearest block.

**Proof.** Monotonicity expresses each field difference as the integral of $l$ over its matched interval. A maximal-length interval with center nearest to $\theta_*$ exists for small $h$ because the maximum is interior. Its average is $L-O(h^2)$. Any shorter type loses a fixed positive amount in the normalized length, since the pattern is finite. For a winning interval the center must converge to $\theta_*$ by compactness and uniqueness. The local inequality $L-l(\theta)\ge a(\theta-\theta_*)^2$ for some $a>0$ forces its center to lie within $O(h)$ of $\theta_*$. For a center $x$ in this range Taylor expansion gives the average
$$
L+\frac{l''(\theta_*)}{2}\left((x-\theta_*)^2+\frac{h^2D^2}{12}\right)+O(h^3)
$$
uniformly. The largest quadratic approximation uses the nearest allowed center. Comparing its value with the true maximum costs at most the same uniform remainder. Multiplication by the length proves the formula.

## Competing phase maxima of arbitrary finite order

Keep the repeated finite pattern and the closed-band differentiability assumption. Suppose that $l=|g'|$ attains its positive maximum $L$ at finitely many points $a$. Allow both endpoints. At each such point suppose
$$
L-l(a+x)=b_a|x|^{p_a}+o(|x|^{p_a}),\qquad b_a>0,\quad p_a>0
$$
on the available side or sides. Put $p=\max_a p_a$ and retain the longest matched length $D>0$ and the set of its midpoints $\mathcal C$ in the reference block. For $h=\pi/m$ define
$$
r_a=\min_{c\in\mathcal C,\ 0\le j<m}|j+c-a/h|,
\qquad
H_p(y)=\int_{-D/2}^{D/2}|y+v|^p\,dv ,
$$
where $j$ is integral. Then
$$
d_N^{\rm field}=hDL-h^{p+1}\min_{a:\,p_a=p} b_a H_p(r_a)+o(h^{p+1}).
$$
In particular no full-lattice rounding beyond the endpoints is allowed. Several maxima with different coefficients can compete at the same order.

**Proof.** Each $r_a$ is bounded by one. A nearest longest interval at any maximum of order $p$ incurs loss at most $O(h^{p+1})$ relative to $hDL$. Hence a winner must have maximum length for small $h$, and its center approaches the finite maximizing set. Near a maximum of order $p_a$ the loss is bounded below by a positive constant times $h^{p_a+1}H_{p_a}(y)$ with $y$ the normalized displacement of the center. For every positive exponent the integral is even, strictly increasing for positive arguments and unbounded there. This follows by differentiating the integral with moving endpoints. Its value at zero is strictly positive. Thus orders smaller than $p$ cannot win, and the normalized displacement is bounded for every winner. Integrating the local expansion is now uniform over these bounded displacements. Minimizing the leading loss first over centers and then over maxima proves the formula.

At $p=2$, $H_2(y)=D(y^2+D^2/12)$, recovering the quadratic term. If a maximum is instead attained on a nontrivial interval, a whole longest matched interval lies in it for all sufficiently large $m$ and the distance is exactly $hDL$. These statements address the metric comparison on a specified band.

## Distribution of the competing correction

Keep the finite maxima hypothesis and take all positive integer repetitions $m$ of the fixed pattern. The scaled losses
$$
Y_m=\frac{hDL-d_N^{\rm field}}{h^{p+1}}
$$
have a limiting empirical distribution, with a formula that allows rational relations between the locations. Retain only sites of order $p$. For each interior site use a circle variable $x_a$ and put
$$
R_a(x_a)=\min_{c\in\mathcal C}\operatorname{dist}(x_a-c,\mathbb Z).
$$
For sites at zero and $\pi$ use the constants $\min\mathcal C$ and $1-\max\mathcal C$ respectively. Let $G$ be the closure in the product of circles of the cyclic subgroup generated by $\alpha=(a/\pi)_a$ for the interior sites. Use a one-point space when there are none. Define the continuous function
$$
V(x)=\min_a b_a H_p(R_a(x_a))
$$
with the endpoint convention above. The limit is the image of normalized Haar measure on $G$ under $V$. The entire set of subsequential limits equals $V(G)$.

**Proof.** For large $m$ an interior site is far enough from either block boundary of the full array that rounding to a nearest integer is unrestricted. Each endpoint uses the nearest allowed extreme block. Thus $Y_m=V(m\alpha)+o(1)$. For every integer vector $k$ the average of $\exp(2\pi i m k\cdot\alpha)$ tends by geometric summation to one if $k\cdot\alpha$ is integral and zero otherwise. These are exactly the Haar averages, by translation invariance under the generator and continuity on the closure. Trigonometric polynomials restricted to $G$ are uniformly dense in the continuous functions by Stone-Weierstrass. Apply this to a continuous test of $V$, using the bounded range to remove the vanishing remainder. Every nonempty relatively open set has positive Haar measure since finitely many translates cover $G$, so all its neighborhoods are visited infinitely often. Compactness gives the converse assertion about limits.

If the interior locations divided by $\pi$ are rational, uniform averaging over one period suffices. If together with one they are rationally independent, the same character calculation gives the full product of uniform circle laws. In that case, to compute the probability of exceeding a level $t$, first require every endpoint value to exceed $t$. Multiply the resulting indicator by the product over interior sites of the lengths of the sets where $b_a H_p(R_a)>t$. These lengths follow by deleting the closed arcs around the finitely many centers where the inequality fails. Dependence can invalidate the product formula even for two sites.

## Weak extra edges over a fixed connected graph

The following comparison allows different transfer cells. It uses a fixed connected base part whose couplings need not be small. We give both a uniform bound independent of the sheet count and an expansion for each fixed lift. We use the conventions and first-zero facts of [Watanabe](https://arxiv.org/pdf/2612.02542). In particular compare his Theorem 8.14 for small couplings and Proposition 9.16 for the matching polynomial in the weak-coupling limit. Our matching polynomial is on the **sheets**. Its edge weights involve the pinned derivatives of an interacting finite graph.

Let $B$ be a fixed finite connected graph with strictly positive ferromagnetic couplings. Take a nonnegative field direction $\lambda$ on its vertices, not identically zero, and lift it unchanged. Write
$$
F(t)=\sum_{\sigma\in\{-1,1\}^{V(B)}}
\exp\left(\sum_{uv}J_{uv}\sigma_u\sigma_v+it\sum_v\lambda_v\sigma_v\right).
$$
Use $F_S$ for the same sum with the spin product on the list $S$ inserted, counting repetitions. Write $T$ for the first positive zero and put $D=-F'(T)$, $F_v(t)=iM_v(t)$. Then $D>0$ and $M_v(T)>0$ for every $v$. These are the signs in Lemmas 2.13 and 2.27 of Watanabe. The imaginary field derivative in coordinate $v$ is $-M_v$. We also use the monotonicity theorem of Camia, Jiang and Newman, stated with the relevant conventions in Theorem 2.10 there. Adding ferromagnetic edges cannot increase the first zero, including when the graph is initially disconnected.

Add a fixed finite list of edges to $B$ with positive couplings $b_e$, allowing parallel edges and no self-loops on the base. Call the result $G$. Consider a finite cover $H$ that is trivial over $B$. After labeling the sheets each extra edge $uv$ has lifts $(u,j)(v,\pi_e j)$. Assume at least one permutation is nonidentity. Put $\delta=\max_{\pi_e\ne1} b_e$.

**Theorem.** There are $c,\eta>0$, depending only on the fixed data and the list of edge endpoints, such that for $\max_e b_e\le\eta$,
$$
t_G-t_H\ge c\sqrt{\delta}.
$$
The estimate allows arbitrarily different scales for the extra edges and arbitrarily many sheets. For a spanning tree $B$ it applies to every nontrivial cover with the indicated couplings. More generally, suppose every cover nontrivial on $B$ already has first zero at most $T-\gamma$ on restriction to $B$ for some fixed $\gamma>0$. Such covers have gap at least $\gamma/2$ over $G$ after decreasing $\eta$ if necessary.

**Proof.** Incorporate all identity-permutation edges into $B'$. The simple zero for $B$ continues analytically in these and the other small couplings by the implicit function theorem. It remains first by uniform positivity away from the zero on the earlier compact interval and the strictly negative derivative near it. Thus the first zero $T'$ for $B'$ satisfies $t_G\ge T'-C\delta$ with $C$ uniform over all subsets of the fixed list. Likewise $t_G\ge T-C'\max b_e$ for the assertion with $\gamma$, and monotonicity on the cover proves that assertion.

Choose a lift of an edge of strength $\delta$ joining distinct sheets. Keep just this one lift beyond the copies of $B'$. On the two joined copies the partition function divided by $\cosh\delta$ is
$$
F_{B'}(t)^2-\tanh(\delta)M_{B',u}(t)M_{B',v}(t).
$$
At $T'-a\sqrt{\delta}$ this is negative for a fixed sufficiently small $a>0$ and all sufficiently small positive $\delta$. Indeed the derivative of $F_{B'}$ is uniformly bounded there and the two $M$ values are uniformly bounded below by a positive number, by continuity at the fixed connected graph. Use $\tanh\delta\ge\delta/2$ for small $\delta$. At zero the expression is positive. The first zero of this pair is therefore at most $T'-a\sqrt\delta$. Adding back all the omitted lifts cannot increase it. Shrinking $\eta$ so that $C\sqrt\eta\le a/2$ proves the claim.

### The matching polynomial on the sheets

For the refinement fix a connected $m$-sheeted cover of this form, $m\ge2$, and let $b_e=z^2 w_e$ with fixed $w_e>0$ and $z>0$. Each lifted extra edge $f$ has weight $w_f=w_e$. Form the multigraph on the sheets, keeping same-sheet edges in a separate loop list. For a nonloop $f$ with base endpoints $u,v$ put
$$
a_f=w_f M_u(T)M_v(T)/D^2.
$$
Let $P(x)=\sum_L(-1)^{|L|}a_L x^{m-2|L|}$, where $L$ runs over matchings of nonloops and $a_L=\prod_{f\in L}a_f$. Let $\xi$ be its largest real root. For this fixed cover,
$$
t_H=T-z\xi+z^2 Q(\xi)/P'(\xi)+O(z^3). \tag{1}
$$
In particular the leading gap from the moving base is $z\xi+O(z^2)$.

Here are explicit rules defining the polynomial $Q$. For each matching of size $k$ begin with the product of $m-2k$ factors $x$ and the $k$ factors $-a_f$. Sum the first-order changes obtained by replacing just one factor at a time as follows,
$$
x\ \mapsto\ x^2 F''(T)/(2D),\qquad
-a_f\ \mapsto\ x a_f\left(M'_u(T)/M_u(T)+M'_v(T)/M_v(T)\right).
$$
Add two kinds of terms. For each single loop at a sheet, with endpoints $u,v$ there, use $w_f F_{uv}(T)/D$. For each unordered pair of nonloops meeting at just one sheet, let $u,v$ be their base ends in that sheet and $r,s$ their ends on the other two sheets. Use
$$
-w_fw_g F_{uv}(T) M_r(T)M_s(T)/D^3 .
$$
In each case multiply by the matching polynomial of the graph after deleting all sheets used by this loop or pair. The empty polynomial factor is one. Repeated spin insertions cancel in pairs.

**Proof of (1).** At $t=T-zx$ divide the lifted partition function by $(Dz)^m\prod_f\cosh(z^2w_f)$, the product running over the added edges only. Expand each remaining interaction as $1+\sigma_u\sigma_v\tanh(z^2w_f)$. A set of $k$ chosen edges meeting $b$ sheets has order at least $2k-b$ after division, since every untouched sheet contributes a zero at $T$. Thus the quotient is analytic at $z=0$. Order zero uses matchings alone. Order one uses their derivatives and sets with exactly one repeated incidence among the $2k$ endpoints counted by sheet. Those are precisely the loop and the two-edge path just described, accompanied by a disjoint matching. This proves the expansion $P(x)+zQ(x)+O(z^2)$ locally uniformly in complex $x$.

For completeness, the largest root of $P$ is positive and simple. The deletion identity on a vertex $v$ of a graph $A$ is
$$
P_A/P_{A-v}=x-\sum_{vu}a_{vu}P_{A-v-u}/P_{A-v}.
$$
Induct on connected graphs. For one vertex the ratio is $x$ and the root is zero. Above the largest root of the components of $A-v$, every quotient in the sum is the reciprocal of the positive strictly increasing deletion ratio at $u$ in its component. The right side increases from minus infinity to plus infinity, since some neighbor lies in a component attaining that largest root and its ratio vanishes there. This proves the induction, including strict dominance over every component root and a positive derivative at the new root. The graph on the sheets is connected by the hypothesis on $H$.

The simple root branch is $\xi-zQ(\xi)/P'(\xi)+O(z^2)$. To see that it gives the first zero, apply the argument principle on a circle about $T$ containing no other zero of $F$. Exactly $m$ zeros of the perturbed partition function stay inside. On a fixed large circle in $x$ containing all roots of $P$, the scaled expansion likewise counts $m$ zeros for small $z$. Hence none near $T$ escapes the scale $O(z)$. For real $z$ all the zeros in $t$ are real by the Lee-Yang theorem, so the simple largest limiting $x$ gives the smallest nearby $t$. Uniform convergence excludes earlier zeros away from $T$. Substitution gives (1). Its remainder is for a fixed cover only. The bound independent of sheet count above uses the single lifted edge instead.

The comparison leaves arbitrary covers with unrestricted added couplings open. A restriction to $B$ which is itself nontrivial requires a separate argument or the uniform gap hypothesis.

## The largest first zero at every sheet count in the weak-edge regime

We keep the hypotheses of the preceding weak-edge theorem. Assume there is at least one extra edge. For each extra edge $e=uv$, form $G_e$ by deleting just that edge from $G$. For $r\ge2$ write $H_e(r)$ for the cover on $r$ copies of $G_e$ in which the missing edge is lifted by one cycle of length $r$. Write
$$
L_e(r)=t_{H_e(r)},\qquad L(r)=\max_e L_e(r).
$$

**Theorem.** There exists $\eta>0$ depending on the fixed core, direction and edge list such that for **every** positive coupling vector with $\max b_e\le\eta$ and **every** $r\ge2$ the following hold.

1. Among connected $r$-sheeted covers trivial on the core, the largest first zero is $L(r)$. Exactly the covers $H_e(r)$ with $L_e(r)=L(r)$ attain it, up to relabeling the sheets.
2. Each $L_e(r)$ is strictly decreasing in $r$, and so is $L(r)$. Over all nontrivial covers trivial on the core, allowing disconnection, the largest first zero is $L(2)$. The equality cases consist of arbitrary single copies of $G$ and one or more maximizing two-sheeted components.
3. These assertions apply to all covers when the core is a spanning tree. They also extend to arbitrary covers under the uniform gap assumption on the core in the preceding theorem.

The statement allows arbitrarily different rates of decay of the couplings. It compares the actual first zeros, including possible ties between different edge types. No uniform lower bound on a difference between two nearly tied edge types is required.

### A two-dimensional transfer

Use subscripts $G_e$ for the partition functions and insertions of the connected graph $G_e$. Temporarily suppress these subscripts and write $T_e$ for its first zero, $D_e=-F'(T_e)$ and $x=\tanh b_e$. Up to the factor $(\cosh b_e)^r$ the partition function of $H_e(r)$ is the trace of the $r$th power of
$$
K(t)=
\begin{pmatrix}
 F(t)&i\sqrt{x}\,M_u(t)\\
 i\sqrt{x}\,M_v(t)&xF_{uv}(t)
\end{pmatrix}.
$$
Indeed index the incoming and outgoing edge selections at each copy by zero and one, splitting the weight of a selected edge between its two ends. Thus $\det K=xD_0(t)$ with $D_0=FF_{uv}+M_uM_v$. This last function is strictly positive on a fixed neighborhood of $T_e$ for small couplings, by continuity and the pinned signs at the limiting core.

For $c_r=\cos(\pi/(2r))$, $L_e(r)$ is the root near $T_e$ of
$$
F(t)+xF_{uv}(t)=2\sqrt{xD_0(t)}\,c_r. \tag{2}
$$
In that neighborhood $(F+xF_{uv})/\sqrt{D_0}$ is strictly decreasing, after the neighborhood and the parameter range are chosen sufficiently small. The derivative at the limiting zero is strictly negative. Before the neighborhood the trace is uniformly positive and the discriminant positive for small $x$. The eigenvalues there are real and the positive one dominates in absolute value if their signs differ. Within the neighborhood divide by $\sqrt{\det K}$. While the normalized trace is at least two, the trace of its power stays positive. For normalized trace $2\cos\theta$ it gives $2\cos(r\theta)$, by the characteristic equation, including the repeated-root limit. Hence (2) selects precisely the first zero. This proves strict decrease with $r$. The maximum of finitely many strictly decreasing sequences is strictly decreasing, by testing the maximizing index at the larger argument.

With
$$
a_e=\frac{M_{B,u}(T)M_{B,v}(T)}{D^2}>0,\qquad q_e=a_e b_e ,
$$
where all coefficients now use the original core, we have
$$
t_G-L_e(r)=2c_r\sqrt{q_e}+o(\sqrt{q_e}). \tag{3}
$$
The error divided by $\sqrt{q_e}$ tends to zero uniformly in $e,r$ as $\max b_f\to0$. Indeed (2) first gives the same formula for $T_e-L_e(r)$ with $a_e$ evaluated on $G_e$ and an $O(b_e)$ error, by the implicit function theorem with $c_r$ in the compact interval $[0,1]$. Also $t_G=T_e+O(b_e)$ by simplicity, uniformly in the other couplings. Finally the coefficients on $G_e$ converge uniformly to those on $B$. In particular every candidate lies strictly below $t_G$.

### A bounded selection of lifted edges

Take a connected cover on $r$ sheets trivial over $B$. Incorporate the identity-permutation edges into $B'$ as before. On the remaining types put
$$
\alpha=\min_{\pi_e\ne1}q_e,\qquad \beta=\max_{\pi_e\ne1}q_e .
$$
Then $T'=t_{B'}=t_G+O(\beta)$. Consider the multigraph on sheets consisting only of intersheet lifts, retaining edge multiplicities. It is connected. Each type contributes degree zero or two at any vertex, including the two parallel edges of a transposition. If every degree is two, the same type must continue at each next vertex. By connectedness there is one cycle of a single type covering all sheets, so the candidate description follows.

For the remaining graphs we show that their gap exceeds that of a candidate. We record a consequence of the matching expansion. Keep a connected selection $K_0$ of at most five intersheet edges in addition to the copies of $B'$, deleting all other lifts outside $B'$. Couplings on retained edges may also be decreased. Give each retained edge of type $e$ the coupling $z^2/a_e$, provided this does not increase its coupling. Let $\xi(K_0)$ be the largest root of its ordinary matching polynomial, with all edge weights one. Monotonicity gives
$$
t_H\le T'-z(\xi(K_0)+o(1)). \tag{4}
$$
For this use only the joined copies. The argument for (1) applies to any fixed selected graph since it expands a product over individual lifted edges. With $B'$ at its own zero in place of $B$, the normalized edge weights tend to one as the base parameters vanish. The quotient at $T'-zy$ therefore converges uniformly on bounded $y$-intervals to the matching polynomial of $K_0$. A sign change across its simple largest root gives (4). Only finitely many selected graphs with marked ends and subsets of the fixed core extensions occur, so this error is uniform even in the original sheet count. No expansion of a determinant or partition function of growing degree is needed.

If $\beta\ge8\alpha$, keep just one edge of maximal type weight with $z=\sqrt\beta$. Its root is one. Thus $t_G-t_H\ge(1-o(1))\sqrt\beta$. By (3) a minimal type gives a candidate of gap at most $(2+o(1))\sqrt\alpha$. The two estimates are strictly separated for small couplings.

Now $\beta<8\alpha$. Choose four edges at a sheet of degree at least four and take $z=\sqrt\alpha$. This is a star, allowing parallel edges. Its largest matching root is two because each matching has at most one edge. If $r\le3$ this already exceeds $2c_r$. For $r\ge4$ one can select a fifth edge giving a strictly larger root. If another edge meets the center, take it. Otherwise if the graph were just the four edges, every leaf would require degree at least two, giving at most two leaves. Since it is not just the four edges, connectedness gives an additional edge meeting at least one vertex of the selected star. For the graph obtained by adding this edge, matching deletion at the new edge gives the old polynomial, with an extra factor of the variable if a new vertex is present, minus the polynomial with the two endpoints removed. At two the first term is zero and the subtracted polynomial is positive. Indeed the remaining graph is edgeless or a star with at most three edges, possibly with isolated vertices. Thus the largest root exceeds two. There are finitely many such multigraphs, so the strict increase has a uniform positive minimum. In (4) the error $O(\beta)$ between $T'$ and $t_G$ is now $o(\sqrt\alpha)$. Formula (3) again provides a candidate with strictly smaller gap.

This proves the connected statement simultaneously for all sheet counts. A disconnected cover has first zero equal to the minimum over components, giving the equality classification by strict decrease. The spanning-tree case follows by lifting the tree from each initial sheet. Under the separate uniform core gap assumption, the excluded covers have a fixed positive gap, whereas (3) tends to zero uniformly. This proves the last assertion.

The weak-edge comparison and the extremizer theorem concern a neighborhood of a fixed interacting graph. They leave the conjecture of [Watanabe](https://arxiv.org/abs/2612.02542) for general couplings open.

## A finite comparison for positive couplings

We give a sufficient test that does not use an unspecified smallness constant. Use the same core and edge list as above. Allow arbitrary positive couplings. We first identify the comparison values using [Watanabe, Lemma 3.4 and Proposition 3.5](https://arxiv.org/pdf/2612.02542#page=20). The strict decrease for a single cyclic family comes from that transfer argument.

For each extra type $e$, take the transfer $K_e$ above built from $G_e$. Its determinant is positive for every real $t$. Indeed the two-terminal matrix of pinned partition sums on the connected graph $G_e$ has positive determinant by the two-terminal lemma. Multiplication by the terminal field phases has determinant one on each side. Summing the pinned entries against the two functions $1,\sigma$ on each terminal multiplies the determinant by four, so $D_0>0$. The two edge factors give $\det K_e=xD_0$. Set
$$
c_e(t)=\frac{\operatorname{tr}K_e(t)}{2\sqrt{\det K_e(t)}},\qquad
L_e(\infty)=\min\{t\in[0,t_G]:c_e(t)=1\}.
$$
The normalized trace starts above one. At zero the off-diagonal entries vanish and the positive entry $F$ exceeds $xF_{uv}$ in absolute value. The trace vanishes at $t_G$ since it is the base partition function divided by $\cosh b_e$. The characteristic equation gives $L_e(r)$ by first hitting $\cos(\pi/(2r))$. This first hit decreases strictly in $r$ by continuity, and each such hit is later than the first hit of one. We justify convergence to that first hit below. Write $L(\infty)=\max_e L_e(\infty)$. The same maximum at finite $r$ satisfies $L(r)>L(\infty)$.

### The test

Choose any nonempty subset $S$ of extra types. Add all types outside $S$ to the core, forming $B'$. Use copies of $B'$ at sheet vertices. Consider the following finite selections of edges, with the actual coupling and marked endpoints of each type in $S$. A selected edge must join different sheets, with its orientation indicating the two marked ends. For each type use at most one incoming and one outgoing edge at any sheet. A star here means four distinct lifted edges incident with one center, allowing parallel edges.

- For $j=2,3$, consider every such star involving at most $j$ sheets. Require its first zero on the joined copies to be strictly less than $L(j)$.
- Consider every such star with one further distinct edge meeting the star and possibly introducing one new sheet. Require its first zero on the joined copies to be at most $L(\infty)$.

Test every $S$. The second list uses at most six sheets. It is harmless to test selections that cannot occur in a connected cover. These are finitely many comparisons of finite systems, with no assertion of an exact decision algorithm for arbitrary real parameters.

**Proposition.** If the tests pass, the connected and disconnected classifications in the preceding theorem hold for covers trivial over the core at these couplings. With a tree core they apply to all covers. If the core has just one independent cycle, the conclusions apply to all covers provided the connected double cover of the core has first zero at most $L(\infty)$.

**Proof.** For a given connected lift use its nonidentity types for $S$. Either its intersheet graph is a single cycle, or it contains a tested selection by the degree and connectedness argument above. Adding back omitted edges and sheets does not increase the first zero. The strict finite inequalities and $L(\infty)<L(r)$ therefore exclude every other connected maximizer. The product over connected components proves the disconnected statement. In a core with just one independent cycle, labeling along a spanning tree leaves one permutation. The preceding transfer argument for that deleted core edge shows that every nontrivial core lift has first zero at most the double-cover value. Adding the extra edges cannot increase it.

There is a useful uniform qualification. The extra test on the double cover is automatic for sufficiently small extra couplings over this fixed core. Its double-cover gap is strictly positive, and (3) passes to $r=\infty$ by uniformity. Thus the weak-edge classification holds unconditionally over a fixed core with one independent cycle. This last conclusion also follows directly by applying the uniform core gap clause. The finite tests themselves need not pass in every weak-edge regime. For instance the four selected edges can omit a much stronger moving type. The separate large-ratio case in the preceding proof avoids imposing such a requirement.

## The first contact and the eventual maximizing types

Continuity alone would allow an early tangency at one followed by a later crossing. For the transfers in the finite test, that cannot occur. In fact write $a=L_e(\infty)$ and $c=c_e$. Then
$$
c'(a)<0,\qquad L_e(r)=a-\frac{\pi^2}{8c'(a)}r^{-2}+O_e(r^{-4}).
$$
For each type there is a convergent series in $r^{-2}$ for all sufficiently large $r$. Consequently, for fixed positive couplings the set of maximizing single-edge types is eventually constant. If the finite tests hold, this determines the possible moving types of the maximizing connected covers in the scope of that proposition at all sufficiently large sheet counts.

**Proof.** The determinant is positive at $a$. Extend its positive square root and $c$ holomorphically to a disk about $a$. By the characteristic equation the trace of the $r$-th power there equals twice the $r/2$ power of the determinant times the Chebyshev polynomial of degree $r$ evaluated at $c$. The power uses the chosen square root. Thus every complex solution of
$$
c(z)=\cos(\pi/(2r))
$$
in this disk is a partition zero of the $r$-cycle, because the omitted coupling factors are nonzero. All these zeros are real by the ferromagnetic Lee-Yang theorem. In the field variable used here, a nonreal $z$ gives field real parts of the same weak sign, with at least one strict sign. Equivalently, one may first make all the field weights positive and pass to the limit by locally uniform convergence and Hurwitz's theorem. The partition function is positive at zero.

Write $c(a+z)=1+Bz^m+O(z^{m+1})$ with $B\ne0$. Such an order exists because the function is real analytic from zero to $t_G$ and has distinct endpoint values. First contact from above gives $(-1)^m B>0$. Set $\epsilon=1-\cos(\pi/(2r))$. Under $z=\epsilon^{1/m}w$, the equation divided by $\epsilon$ has left side converging locally uniformly to $1+Bw^m$. If $m$ is even, $B>0$ and the polynomial has no real zero. If $m\ge3$ is odd, it has a nonreal zero as well. A small circle about any one of these simple nonreal roots would give a nonreal partition zero for all large $r$ by Rouché's theorem. Hence $m=1$ and $B<0$.

The local inverse now gives a hit just to the right of $a$, and this is the first hit since $c>1$ before $a$ and $c$ is strictly decreasing in a neighborhood. Substitution of the entire series of $\cos((\pi/2)\sqrt v)$ at $v=r^{-2}$ proves the expansion. Among finitely many types compare the resulting real analytic functions near zero from the right. Distinct series have fixed relative order there by their first differing coefficient. Identical series give an exact tie. Indeed an identical pair of inverse branches forces the two normalized traces to agree by analytic continuation on $[0,t_G]$, hence the tied first hits agree for every positive integer $r$. This proves stabilization without assuming a numerical threshold for the sheet count.

## Band monotonicity and a finite test for ties

Write $h_v$ for the nonnegative field weights in the phase $it h_v$, $H=\sum_v h_v>0$, and $n$ for the number of vertices of the base graph. In the notation of the finite comparison, put
$$
d_e(t)=\cosh^2(b_e)\det K_e(t).
$$
The common numerator identity gives $c_e(t)=Z_G(t)/(2\sqrt{d_e(t)})$, where $Z_G$ is the partition function evaluated along this field. In particular, the comparison of two types at the same argument involves only two determinants.

**Proposition.** Each $c_e$ decreases strictly with nonzero derivative on $[L_e(\infty),t_G]$. Regard the first hit at level $\cos(\pi/(2r))$ as a function of real $r\ge1$. Two distinct such functions have at most
$$
(3^n-1)\big(1+\lfloor 2Ht_G/\pi\rfloor\big)
$$
coincidences for $1<r<\infty$. Agreement of their series at infinity through the coefficient of $(r^{-2})^{3^n-1}$ forces an exact tie for every $r$. If all field weights are equal, $3^n$ can be replaced in both tests by $2n+1$.

**Proof.** At a point where $|c_e|<1$, a first nonconstant Taylor term of degree $m\ge2$ would force nonreal solutions at nearby real levels on at least one side. For $m=2$ choose the side opposite the sign of the quadratic term. For $m>2$ either side gives a nonreal simple root in the rescaled limiting polynomial. The levels $\cos((2j-1)\pi/(2r))$ for integers $1\le j\le r$ are dense. Apply the same small-circle argument as at first contact along a sequence of those levels. Every resulting solution is a zero of a cyclic lift, contrary to Lee-Yang. Hence the derivative does not vanish on this open band. After the first contact the function starts decreasing, and stays positive up to the first zero of $Z_G$. It cannot leave the band before reaching zero since its derivative cannot change sign inside. The derivative at zero level is also nonzero.

Each transfer entry is a linear combination of exponentials with frequencies $\sum_v h_v\sigma_v$ for spins $\sigma_v=\pm1$. Hence $d_e-d_f$ has frequencies among $2\sum_v h_v j_v$ with $j_v\in\{-1,0,1\}$. There are at most $3^n$ distinct frequencies, or $2n+1$ for equal weights. If the difference is identically zero, the normalized traces agree. Otherwise write $N$ for the actual number of frequencies after combining terms. A zero has order at most $N-1$ by the Vandermonde determinant of derivatives. At a common first contact, the difference of normalized traces is the determinant difference times a nonvanishing analytic factor, since $Z_G$ is positive there. Passing to local inverses preserves this order by factoring the difference quotient of either invertible function. Composition with the level as a function of $r^{-2}$ also preserves it, since the linear coefficient is nonzero. This proves the series test, including the case of different constant terms.

For completeness, on any closed interval shorter than $\pi/(2H)$ the nonzero real exponential sum here has at most $N-1$ distinct zeros. Remove a nonzero frequency pair $\pm\omega$ by applying $\partial_t^2+\omega^2$. With $b$ the interval midpoint, $u=\cos(\omega(t-b))$ is positive. The operator takes $f$ to $(u^2(f/u)')'/u$, so at most two zeros are lost by Rolle's theorem. Induct on the number of pairs, ending at a nonzero constant or a single sinusoid. A single sinusoid has at most one zero there. Partition $[0,t_G]$ into the stated number of equal intervals. A common hit for $r>1$ requires $d_e=d_f$ at its argument, and different $r$ give distinct arguments. This proves the coincidence bound. These tests compare cyclic types and leave the hypotheses for comparison with other lifts unchanged.

## A smaller finite test from the two terminal spins

**Corollary.** For two added edges $e,f$ with distinct endpoints on each edge, let $S_e,S_f$ denote the two endpoint sets. Allow these sets to coincide. Put
$$
N_0=2\cdot3^{n-2}-3^{n-|S_e\cup S_f|},\qquad
\Omega=2\max_{g=e,f}\sum_{v\notin S_g} h_v .
$$
The series test above needs only the coefficients of orders zero through $N_0-1$ in $r^{-2}$. The bound on the number of coincidences of distinct functions becomes
$$
(N_0-1)(1+\lfloor\Omega t_G/\pi\rfloor).
$$
For equal positive fields one can use $2n-3$ instead of $N_0$. One may also replace $N_0$ by the number of distinct frequencies in the union described below, without computing any coupling coefficients.

Indeed use the pinned two-terminal matrix before summing against $1,\sigma$. The change to these two functions and the edge factors multiply its determinant by a nonzero constant independent of the field parameter. In each determinant product the two configurations have opposite spins at each terminal. Thus the terminal phases cancel. The frequencies of $d_g$ lie in
$$
\left\{2\sum_v h_v j_v:\ j_v\in\{-1,0,1\},\ j_v=0\text{ on }S_g\right\}.
$$
Counting the union of the two index sets before mapping to frequencies gives $N_0$. With equal fields the integer sum ranges only from $-(n-2)$ to $n-2$. Apply the preceding Vandermonde and Rolle arguments with this frequency count and maximum absolute frequency. When $\Omega=0$ only a constant remains. In particular equality of first contacts already suffices in this case. In any case agreement through the specified order forces identity of the determinants and then agreement of all the first hits. The comparison is between two cyclic families at the same couplings.

## Path support and a polynomial comparison

For $g=e,f$ let $\mathcal D_g$ consist of the subsets $U$ of vertices whose induced positive-coupling graph in $G_g$ contains a path joining the two terminals of $g$. The endpoints are included in the path. Then the exact frequency support of $d_g$ is
$$
\mathcal F_g=\left\{2\sum_v h_v j_v:
 j_v\in\{-1,0,1\},\quad \{v:j_v=0\}\in\mathcal D_g\right\}.
$$
In particular equality of the two determinants requires the two supports to be identical. In the finite test above one may take $N=|\mathcal F_e\cup\mathcal F_f|$ in place of $N_0$ and use
$$
\Omega=2\left(\sum_v h_v-\min_{g=e,f}\min_{U\in\mathcal D_g}\sum_{v\in U}h_v\right).
$$
These tests need no expansion of the transfer powers.

Indeed the pinned determinant differs from $d_g$ by a strictly positive constant. Use the disagreement expansion in the proof of the leading exponent above. On the set $U$ of disagreements the first spin at the first terminal is fixed, and the determinant sign is the product of the two terminal spins in the first configuration. Every edge between $U$ and its complement has canceling interaction exponents. On $U$ summation gives half of the unnormalized zero-field two-point function with doubled couplings. Expansion in hyperbolic tangents gives positive terms for the edge subsets with odd degree exactly at the terminals. Such a subset exists precisely when $U\in\mathcal D_g$. Each choice of the agreeing spins off $U$ has strictly positive remaining coefficient. Thus there is no cancellation even if several words give the same frequency. Positivity is asserted separately for the two determinants, before subtraction.

**Commensurate fields.** Suppose $h_v=m_v h$ with $h>0$ and positive integers $m_v$. Put
$$
b_g=\min_{U\in\mathcal D_g}\sum_{v\in U}m_v,\qquad
m=\sum_v m_v-\min(b_e,b_f).
$$
Agreement of the coefficients at orders zero through $m$ in $r^{-2}$ forces identity. Distinct functions have at most $m$ common first hits at $r>1$. For equal fields take all $m_v=1$. Then $m$ is $n$ minus the smaller of the two shortest terminal path sizes counted in vertices. In a simple graph the deleted edge cannot itself be this path, so $m\le n-3$.

To prove this, flip all spins in the pinned expansion and interchange the two configurations to restore the first terminal convention. The coefficients at opposite frequencies are equal. The cosine multiple-angle polynomials therefore give $d_g(t)$ as a polynomial in $\cos(2ht)$ of degree exactly $\sum_v m_v-b_g$. The highest coefficient cannot cancel within one determinant. By the ferromagnetic first-zero comparison cited above, $t_G\le\min_v\pi/(2h_v)\le\pi/(2h)$, using the disconnected zero-coupling graph. All contacts and first hits in the comparison are in $(0,t_G)$. On this interval $\cos(2ht)$ is injective with nonzero derivative. Thus a nonzero difference of the polynomials has at most $m$ distinct zeros there, and the order at a common contact is at most $m$. The inverse-function argument above transfers the order to $r^{-2}$, including when $m=0$ and the contacts alone are tested. This comparison does not require the two terminal sets to be disjoint.

## Exact ties under separation of the field frequencies

Consider two distinct moving edges $e,f$ with distinct endpoints on each edge and with $G-\{e,f\}$ connected. The latter condition holds whenever both are extra edges over the fixed connected core. Edges with the same endpoint set are allowed. All retained edges have positive couplings.

Call the fields separating if different words in $\{-1,0,1\}^n$ have different sums $\sum_v h_v j_v$. Equivalently no nonzero vector with entries in $\{-2,-1,0,1,2\}$ has zero dot product with the field vector. This is only a finite exclusion. For example powers of three with different nonnegative exponents work, since the largest place dominates twice the sum of all smaller places.

**Theorem.** For separating positive fields, two types have identical first-hit functions exactly when they have the same endpoints and the same coupling. For distinct endpoint sets, even the determinant supports differ. For identical endpoints the type with smaller coupling has a strictly larger first hit at every real $r>1$ unless the couplings agree. This last comparison requires no frequency separation, only the field hypotheses for the band theorem.

**Different endpoint sets.** Suppose that some further edge is parallel to $e$. The two terminals of $e$ alone form an admissible disagreement set for $e$, but cannot contain both terminals of $f$. A word zero exactly on this set gives the required distinction by the support theorem and separation. Interchange the roles for a parallel copy of $f$. Otherwise retain one representative of each class of parallel edges in the rest of the graph. The resulting simple graph contains a cycle through $e$ avoiding $f$, by the assumed connectivity. If the supports agreed, every chordless cycle containing $e$ would contain both endpoints of $f$, since its vertex set contains a terminal path after deleting $e$. It must therefore contain the edge $f$ itself, since that edge could not be a chord. The reverse implication also holds. Every cycle is a sum modulo two of chordless cycles, by splitting along chords until there are none. Membership of $e$ and $f$ would then agree on every cycle, a contradiction. The inverse-branch argument for the first contact excludes an identical hit function. In particular only finitely many sheet counts can give ties.

**Identical endpoints.** Let $P$ be the pinned two by two matrix on $G-\{e,f\}$, in spin order $+,-$. Write $A=P_{++}P_{--}$ and $B=P_{+-}P_{-+}$. Up to a common strictly positive normalization factor,
$$
d_e=\sinh(2b_e)(e^{2b_f}A-e^{-2b_f}B),
\qquad
d_f=\sinh(2b_f)(e^{2b_e}A-e^{-2b_e}B).
$$
Indeed the change of basis to $1,\sigma$ supplies a factor four and $\cosh^2(b_e)\tanh b_e=\sinh(2b_e)/2$. The remaining parallel edge multiplies the two diagonal entries by $e^{b_f}$ and the other entries by $e^{-b_f}$, and conversely. Their difference in this normalization is $\sinh(2(b_e-b_f))\det P$. The connected two-terminal positivity lemma makes its sign strict whenever the couplings differ. On $0<t<t_G$ the common numerator is positive. At the hit of the smaller coupling the normalized trace of the larger coupling is already below the target, so its first hit occurred earlier. Equal couplings give identical determinants and traces.

This criterion concerns identity of cyclic families. It does not rule out isolated crossings for distinct terminal sets or replace the hypotheses needed to compare with all connected covers.

## Tuning one coupling without field separation

**Proposition.** Fix $e,f$ under the same connectivity and positivity hypotheses, with any allowed fields. Fix every coupling other than $b_e$. Then at most one choice of $b_e>0$ gives identical first-hit functions for $e$ and $f$. This remains true for equal fields. There is an explicit test for the only candidate, even if the edge pair is part of a larger collection.

**Proof.** Set $x=2b_e$ and specialize the two determinants to zero field parameter $t=0$. Omit their common strictly positive normalization, which may depend on $x$. We have
$$
d_e(0)=A\sinh x,\qquad
d_f(0)=B\cosh x+C\sinh x+D ,
$$
where the four coefficients are independent of $x$, with $A>0$, $B,C,D\ge0$ and $B+D>0$.

Indeed the determinant for $e$ uses the pinned model with $e$ deleted, times the indicated factor. Its positivity follows from connectivity. In the disagreement expansion for $f$ the edge $e$ either crosses the disagreement boundary or lies entirely in one part. In the first case it contributes a constant. In the second, expand its factor as $\cosh x+\sigma_i\sigma_j\sinh x$. At $t=0$ the two parts have zero field. The even-subgraph expansion on the agreeing part and the terminal parity expansion on the disagreeing part give nonnegative coefficients in both cases. Inserting $\sigma_i\sigma_j$ just toggles the two parity conditions. Fixing the first terminal is equivalent to dividing the unrestricted sum by two, since the integrand is invariant under simultaneous spin reversal on that part. Deleting $e$ leaves a path between the terminals of $f$ in the graph without $f$, proving $B+D>0$.

Identity requires equality at zero by the determinant criterion. After division by $\sinh x$ the second expression is strictly decreasing from infinity to $B+C$. Thus there is no candidate if $A\le B+C$. Otherwise the unique candidate is obtained from the root $y>1$ of
$$
(A-C-B)y^2-2Dy-(A-C+B)=0
$$
by taking $x=\log y$. The candidate must still pass the full determinant test. Evaluating at zero alone does not imply identity.

For a finite graph with a fixed connected core, a choice of the extra positive couplings with an absolutely continuous joint law almost surely yields no identical pair of types, by integration in one variable and a finite union. Consequently, almost surely there is a sheet count beyond which the cyclic comparison has no ties. This conclusion uses the finite-crossing theorem and makes no claim about other lifts outside the hypotheses of the covering theorem.

### Varying both couplings

In fact the identity locus has a simple dichotomy. Keep the graph, fields and every other coupling fixed under the preceding hypotheses. In coordinates
$$
u=\tanh b_e,\qquad v=\tanh b_f
$$
in the open unit square, the set where the determinants agree at zero is a connected increasing analytic graph. Either the first-hit functions agree everywhere on this graph, or they agree at no more than four points of the whole square.

To prove this, use the disagreement expansion for each determinant with its own edge deleted, leaving the other edge variable. After the common normalization is removed, divide their difference by $\sinh(2b_e)\sinh(2b_f)$. At each fixed $t$ the result has the form
$$
G_t(u,v)=a_t/u+b_t u-c_t/v-d_t v+e_t
$$
up to an overall sign. Indeed the term from the remaining edge is a linear combination of its hyperbolic cosine, hyperbolic sine and a constant. Division uses $\coth(2b_e)=(1+u^2)/(2u)$ and $1/\sinh(2b_e)=(1-u^2)/(2u)$, and likewise for $v$. Write $a,b,c,d,e_0$ for the coefficients at zero. The parity and connectivity argument gives
$$
a>0,\quad |b|\le a,\qquad c>0,\quad |d|\le c .
$$
Here the sign is chosen so the terms involving $u$ come from the determinant for $f$. Each of $a/u+bu$ and $c/v+dv$ decreases strictly, with nonzero derivative, from infinity to a finite limit. Equating them up to the additive constant proves the graph assertion by intersecting their ranges.

By the determinant criterion, identity of first hits is equivalent to $G_t=0$ for every $t$. Suppose some $G_t$ does not vanish identically on the zero-parameter graph. Subtract $(a_t/a)G_0$ to eliminate $1/u$. If the coefficient of $u$ also vanishes, multiplying by $v$ gives a nonzero polynomial of degree at most two. Otherwise the equation for a common zero reads
$$
u=L(v)=A v+B+C/v .
$$
Substitution in $G_0=0$ gives the polynomial equation
$$
v^2\{a+b L(v)^2+(e_0-c/v-dv)L(v)\}=0
$$
of degree at most four. If the polynomial vanishes identically and the two equations meet in the open square, the implicit function theorem forces the graph to agree locally with $L$. Real analyticity on the connected interval then forces $G_t$ to vanish on the whole graph, contrary to the choice of $t$. This proves the dichotomy. In particular five distinct pairs giving identity would suffice to conclude identity along the entire graph. The statement counts pairs giving identical functions, without counting isolated crossings of different functions.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
