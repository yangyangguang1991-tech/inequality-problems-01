# Truncated boxes and illumination in three dimensions

Yang-Guang Yang

## Question

Which retained vertices of a cube force six or seven smaller positive homothets to cover a body?

## Result and approach

Let $K$ be a compact convex body in the three-dimensional unit cube retaining exactly six cube corners. The retained corners force at least six translates of strictly smaller positive copies. For opposite missing corners or two missing corners on a face diagonal the construction uses six. With adjacent missing corners the number rises to seven precisely when $K$ meets their common edge.
There are three orbits of missing pairs under cube symmetries. The lower bounds use incompatible boundary points. The constructions must cover the body between retained vertices as well, including curved portions. For a designated face of codimension at least two the count is exact even with contact. An additional term counts the fewest corners meeting all trace faces. The additional term is a chromatic number, and every finite nonempty simple graph can occur in this construction.

## Scope and attribution

The designated-face result is a count under retained-corner hypotheses. It does not decide the unrestricted seven-copy question in dimension three.

## Missing faces of codimension at least three

Let $k\ge3$, $t\ge0$, $Q_j=[0,1]^j$. A compact convex body $K\subseteq Q_k\times Q_t$ contains every corner outside the face $\{\mathbf1\}\times Q_t$ and is disjoint from that face. Write $P$ for its projection to the first $k$ coordinates and $\lambda=\max\{a:a\mathbf1\in P\}$. Then the minimum number of strictly smaller positive copies is $m=(2^k-1)2^t$ and the optimal common scale for $m$ copies is $\lambda$. There is no product assumption on $K$.

**Proof.** Each copy of scale less than one contains at most one retained corner by coordinate widths. With exactly $m$ copies each therefore contains a corner with a zero in the first $k$ positions. A point of $K$ above $\lambda\mathbf1$ consequently requires scale at least $\lambda$. Conversely, let $H=Q_k\cap\{\sum x_i\le k-1\}$. The retained hull is $H\times Q_t$. The construction of Section 13 covers $P$ by $2^k-1$ translates of $\lambda H$. This containment in copies of the retained hull is essential. Also $\lambda\ge(k-1)/k\ge1/2$, so the $2^t$ corner translates of $\lambda Q_t$ cover $Q_t$. Take all products and use $H\times Q_t\subset K$. Disjointness and compactness give $\lambda<1$. The retained corners and one point over the diagonal endpoint form a witness of minimum possible cardinality $m+1$.

## Exact covering number when the designated face can meet the body

Let $k\ge2$, $t\ge0$, $Q_j=[0,1]^j$. Suppose $K\subseteq Q_k\times Q_t$ is compact and convex and contains every cube corner outside $\{\mathbf1\}\times Q_t$. It has interior by the retained hull. Put $C=\{z:(\mathbf1,z)\in K\}$. For $z\in C$ let $F(z)$ be the smallest face of $Q_t$ containing $z$, allowing the full cube. Write $\tau(C)$ for the minimum number of corners of $Q_t$ meeting every $F(z)$, with $\tau(\varnothing)=0$. The zero-dimensional cube consists of one point. Then the minimum number of strictly smaller positive homothets covering $K$ is exactly
$$
(2^k-1)2^t+\tau(C).
$$
Thus the number depends only on incidences with faces. The formula includes contact sets of lower dimension and bodies containing some or all of the corners of the designated face.

**Lower bound.** Widths separate all the required corners and also separate each of them from the designated face. For any other copy, the last $t$ coordinates of points of contact with that face cannot include both zero and one in the same position. Choose a single corner agreeing with all the observed endpoint coordinates. It belongs to $F(z)$ for every point of the trace covered by this copy.

**Illumination criterion.** A vector points strictly inward at a boundary point if it has negative scalar product with every nonzero outward supporting normal there. Indeed otherwise a sequence of failed small steps supplies a limiting separating unit normal with nonnegative product. This condition is open in the boundary point by compactness of unit normals. A finite system illuminating the boundary suffices. Every interior point lies on a segment to a boundary point and is illuminated as well. Use a finite subcover and convexity to take a common positive step for which each point is sent into the interior by some direction. Compactness then permits a small common contraction about an interior point of $K$, followed by the opposite translations.

For a supporting normal $(a,c)$ at $(x,z)$ set $g=\max_{u\in Q_t}c\cdot(u-z)\ge0$. The retained hull gives
$$
a\cdot x\ge \max_{b\in\{0,1\}^k,\ b\ne\mathbf1}a\cdot b+g .
$$
If any $a_i\le0$, the maximum is the full cube maximum. Then $g=0$, and every nonzero component of the normal is supported on an endpoint coordinate with the outward sign. Otherwise every $a_i>0$ and
$$
\sum_i a_i(1-x_i)+g\le\min_i a_i .
$$

**Trace.** For each of the $\tau(C)$ chosen corners $w$ start with $(-\mathbf1,\mathbf1-2w)$. At $x=\mathbf1$ every supporting normal has $a\ge0$, and in the strictly positive case $g\le\min_i a_i$. When $w\in F(z)$, $c\cdot(\mathbf1-2w)$ can be positive because of interior coordinates close to an endpoint. We therefore multiply the last component of each of these directions by a common small $\eta>0$. To justify this choice, at each $z\in C$ choose one compatible $w$. On a relative neighborhood of $z$, all distances to the endpoint opposite $w_j$ are bounded below by some $\rho>0$. Finitely many such neighborhoods suffice, so $\rho$ can be common. A positive summand in $c\cdot(\mathbf1-2w)$ then contributes at least $\rho |c_j|$ to $g$. Thus $\eta<\rho$ works for strictly positive $a$. When $g=0$ all nonzero components of $c$ point outward at endpoints agreeing with $w$, giving the required strict sign also when $a=0$.

**Remaining boundary.** The illuminated open set contains the trace. Its compact complement in the boundary, if nonempty, satisfies $\min_i x_i\le1-\epsilon$ for some $0<\epsilon\le1$. For every proper subset $S$ of the first $k$ coordinates use the vector with entries $-1$ on $S$ and $\epsilon/4$ elsewhere, paired with $(\mathbf1-2w)/8$ for every corner $w$ of $Q_t$. At a given point take $w$ a nearest corner to $z$ coordinate by coordinate. Then $c\cdot(\mathbf1-2w)\le2g$. If $x$ has zeros, leave precisely those positions outside $S$. Otherwise omit only a smallest coordinate. The endpoint case above gives strict inward pointing. In the strictly positive case there can be at most one zero. The omitted coordinate $i$ has $a_i\le\min_j a_j/\epsilon$. At least one negative direction component remains since $k\ge2$. The scalar product is at most $(-1+1/4+1/4)\min_j a_j<0$. This proves the upper bound. When the trace is empty the second construction alone suffices.

For $t=1$, the correction is zero for an empty trace, two if it contains both endpoints and one for every other nonempty trace. This recovers the adjacent missing pair in three dimensions. The count does not determine the optimum common scale in the contact case.

## All finite graph coloring problems occur in the trace term

For any nonempty trace, keep only the inclusion-minimal faces among the finitely many distinct $F(z)$, $z\in C$. Form a graph on these faces, joining disjoint pairs. Then $\tau(C)$ equals its chromatic number. Indeed a pairwise intersecting family of cube faces has a common corner. The fixed zero and one coordinates never conflict and all remaining coordinates can be filled arbitrarily. Assigning a hitting corner to each face therefore gives a coloring, and each color class can in turn be hit by a single corner. Larger faces impose no further conditions.

Conversely take any nonempty finite simple graph. Use one coordinate per edge and one per vertex in the trace cube. In the face for vertex $v$ fix the private coordinate of $v$ at zero. For each incident edge fix its coordinate at zero or one according to which end is $v$, using opposite values at the two ends. Leave all other coordinates free. These faces are incomparable by their private coordinates and have the prescribed disjointness graph. Take their centers and let $K$ be the convex hull of these points on the designated face together with the required outside corners. Its trace is exactly the convex hull of the centers, by the supporting hyperplane of the designated face. If a convex combination belongs to a cube face, all positively weighted centers belong to that face by the defining coordinate constraints. Hence each minimal trace face is one of the constructed faces, and each constructed face occurs since its center is relatively interior. This proves the converse, including isolated vertices. In the exact counting formula any finite chromatic number and every finite disjointness graph can thus arise when the dimension is allowed to vary.

## Several missing corners with overlapping neighborhoods

The following counting result in dimension at least three is the sufficient direction of [Alon Schejter, Theorem 8](https://hexagonmath.org/pdf/2612.01032v1#page=9), which also proves necessity for a guarantee over all bodies with the same retained corners. We include a proof using supporting functionals. The later optimization of the common scale takes the retained hull as its body.

**Theorem.** Let $K$ be a convex body inside $[0,1]^d$, $d\ge2$. Let $M$ consist of the cube corners absent from $K$. Suppose no two corners of $M$ are adjacent, and every retained corner has at least one retained neighbor. The minimum number of strictly smaller positive homothets covering $K$ is exactly $2^d-|M|$. In particular the formula holds if the missing corners have pairwise Hamming distance at least three.

**Proof.** Coordinate widths give the lower bound. For $m\in M$ write $q_i^m(x)=|x_i-m_i|$. By compactness choose $0<\eta<1$ such that $\max_i q_i^m(x)\ge\eta$ for every $m\in M$ and $x\in K$. When $M$ is empty take any such $\eta$. Fix $0<\epsilon<\eta$. Assign each retained corner a direction pointing inward from that corner in every coordinate. Give a coordinate magnitude $\epsilon$ if the neighbor reached in that coordinate is missing and one otherwise.

Take a boundary point $x$. Call $m$ close if $\sum_i q_i^m(x)\le1$. If a close corner exists, reflect coordinates so one such corner is zero. Pick $i$ with $x_i\ge\eta$ and set $v=e_i$, a retained neighbor. This corner agrees with every endpoint coordinate of $x$, since $\sum_j x_j\le1$ and $x_i>0$. Any other close corner differs from zero at precisely two positions, by the triangle inequality and nonadjacency. Both distances from $x$ equal one. Thus the differing positions are $i$ and some $j$, with $x_i+x_j=1$. For this other corner $v$ is again a neighbor and the distance from that corner in the coordinate leading to $v$ is $1-x_j=x_i\ge\eta$. If no corner is close, take for $v$ any retained corner agreeing with the endpoint coordinates of $x$. Such a corner exists because a positive-dimensional cube face contains an edge.

Use the assigned direction at $v$. For any nonzero supporting functional of $K$ at $x$ which attains its full cube maximum there, the direction is strictly inward by the endpoint agreement. Otherwise all maximizing cube corners are missing. There is just one such corner $m$, since a positive-dimensional maximizing face contains an edge. In coordinates measured from $m$, the point $x$ minimizes $\sum_j w_j q_j^m$ on $K$ with all $w_j>0$. Comparison with the retained neighbors gives
$$
\sum_j w_j q_j^m(x)\le\min_j w_j .
$$
Thus $m$ is close and $v$ its neighbor, say along coordinate $i'$, with $q_{i'}^m(x)\ge\eta$. Hence $w_{i'}\le\min_j w_j/\eta$. In coordinates measured from $m$ the direction has component $-\epsilon$ there and positive components elsewhere, at least one of magnitude one by the retained-neighbor assumption. The change of the minimized functional is strictly positive since $\epsilon<\eta$. This proves illumination throughout. A sufficiently short common step, compactness and a slight contraction give the claimed cover.

When the missing corners have mutual distance at least three, a retained corner can have at most one missing neighbor. The hypotheses then follow since $d\ge2$.

## Sharp common scale for the convex hull of the retained vertices

Suppose $d\ge3$ and the nonempty set $M$ of missing vertices contains no adjacent pair. Let $H$ be the convex hull of all retained vertices and put $N=2^d-|M|$. Then $N$ is the least number of smaller copies for $H$ even if a retained vertex is isolated. When $d\ge4$ the optimal common ratio for $N$ copies is exactly
$$
1-1/d.
$$
In dimension three the ratio $3/4$ always suffices and is best possible uniformly over $M$. For pairwise distances at least three the exact ratio $1-1/d$ also holds in dimension three. The restriction to the hull matters here. The preceding illumination theorem allowed curved boundary pieces.

**Proof.** Use the distances $S_m(x)=\sum_i |x_i-m_i|$. First,
$$
H=\{x\in[0,1]^d:S_m(x)\ge1\text{ for every }m\in M\}.
$$
Indeed the open corner cuts $S_m<1$ are pairwise disjoint by the triangle inequality. The section $S_m=1$ of the cube is the simplex on the neighbors of $m$, all retained. An extreme point on such a section must therefore be a retained neighbor. A vertex off all such sections must be a retained cube vertex. The center satisfies all inequalities strictly.

Coordinate widths force each of the $N$ retained vertices into a different copy. For any missing $m$ the mean of its neighbors belongs to $H$ and differs in at least one coordinate by $1-1/d$ from every retained vertex. This proves the lower bound even when translations may extend outside the cube.

Set $\tau=1/d$ for $d\ge4$ and $\tau=1/4$ for $d=3$. If the pairwise distances are at least three, use $\tau=1/d$ also for $d=3$. Use the copies $\tau v+(1-\tau)H$ at the retained vertices $v$. For $x$ to belong to such a copy we need the coordinate bounds
$$
\tau v_i\le x_i\le \tau v_i+1-\tau
$$
and
$$
S_m(x)\ge1+\tau(\operatorname{dist}(v,m)-1)\quad(m\in M),
$$
where the distance is Hamming distance. These conditions suffice by the description of $H$.

Fix $x\in H$ and choose $m\in M$ minimizing $S_m(x)$. Reflect coordinates so $m=0$. Let $Q=x_i$ be a largest coordinate and $Q'$ a second largest. Suppose first that $Q'>1-\tau$. A nearest cube corner $v$ must be retained since $m$ is not a nearest cube corner. The coordinate bounds hold by rounding. For each missing corner at distance $k$ from $v$ its distance sum at $x$ is at least $k/2$ and at least $S_m(x)>2(1-\tau)\ge1+\tau$. These estimates suffice when $k\le2$ or $k\ge4$, and at $k=3$ for $\tau\le1/4$. In the remaining case $d=3,\tau=1/3,k=3$, that missing corner is opposite $v$. Its distances in the largest two coordinates exceed $2/3$ and the third is at least $1/2$, which suffices.

Now suppose $Q'\le1-\tau$. Take the neighbor $v$ of $m$ along coordinate $i$. It is retained, $Q\ge1/d$ and the coordinate bounds hold. The required distance sum at $m$ is just one.

For a second missing corner $m'$ let $k$ be its distance from $m$. If it differs in coordinate $i$, then $S_{m'}(x)\ge k/2$ by the minimal choice of $m$ and the triangle inequality. This suffices since $\operatorname{dist}(v,m')=k-1$. Otherwise $S_{m'}(x)\ge k/2+Q$, by adding the two distance sums and retaining the common contribution $2Q$. For $k\ge3$ this is at least $1+k\tau$ since $d\ge4$ in this case. For $k=2$ use also $S_{m'}(x)\ge2-Q$, by maximality of $Q$. Thus $S_{m'}(x)\ge3/2\ge1+2\tau$. This proves all the inequalities.

In the three-dimensional parity example the retained vertices form a simplex. Every copy must contain one vertex. In barycentric coordinates the difference of the vertex from the centroid in its own coordinate is $3/4$, so a smaller common ratio is impossible. This proves uniform sharpness.

## Completing the common-scale classification in dimension three

For $d=3$ the exact ratio for $N$ copies of the retained hull is $2/3$ for every nonempty independent deletion except the deletion of an entire parity class. In that exception it is $3/4$. With no deletions it is $1/2$ by the eight half-cubes and volume.

**Proof.** If a deleted pair is opposite, every other cube vertex is adjacent to one of the pair. This case and the single deletion are already settled. All other deletions have the same parity, and we can assume that at most three vertices have been deleted. Choose the nearest missing vertex as above, send it to zero and order the coordinates so $x_1\ge x_2\ge x_3$. All other missing vertices now have exactly two ones.

Use $\tau=1/3$. If $x_2>2/3$, the nearest-corner argument above applies, including its estimate for a missing corner opposite the chosen vertex. Otherwise the neighbor along coordinate one meets the coordinate bounds. Its only possible obstruction is the missing vertex $(0,1,1)$, because each other missing vertex is adjacent to that neighbor. For this obstruction to occur we must have
$$
2+x_1-x_2-x_3<5/3.
$$
Thus $x_3>1/3$ and $x_1<x_2+x_3-1/3$. Minimality of the distance to zero gives $x_2+x_3\le1$, hence $x_1<2/3$. All three coordinate neighbors now meet the coordinate bounds. There are at most two additional missing vertices, each opposite just one neighbor. Some neighbor has no missing opposite and works. The common lower bound and the simplex case were proved above.

This completes the scale problem for these hulls. The seven-copy problem for general three-dimensional bodies still allows boundary points outside the retained hull.

## One extra copy of a cube with independent deletions

Let $d\ge5$. Keep the retained hull $H$ of the preceding theorem. Suppose now that $M$ has at least two members and no adjacent pair. Put $N=2^d-|M|$. The optimal common scale for $N+1$ copies is
$$
\begin{cases}
1-2/(2d-1),&\text{if all missing vertices lie in a common cube facet},\\
1-1/d,&\text{otherwise}.
\end{cases}
$$
Two extra copies always suffice for scale $1-2/(2d-1)$. Thus the first strict improvement over the $N$-copy value requires exactly one or two extra copies according to this facet test.

**Obstruction.** At scale $1-\tau<1$, reserve one distinct copy containing each retained corner. Every point whose distances in all coordinates from a missing corner $m$ are strictly below $\tau$ must avoid every reserved copy. Indeed the retained vertex in such a copy differs from $m$ in at least one coordinate and that full coordinate width is only $1-\tau$.

For $\tau>1/d$ this applies to the center of the simplex of neighbors of each $m$, with all coordinate distances $1/d$. If the missing corners lie in no common facet, both bits occur in each position. A single additional copy $u+(1-\tau)H$ would have to satisfy
$$
\tau-1/d\le u_i\le1/d\quad\text{for every }i.
$$
Write $S_m^\tau(u)$ for the sum using $u_i$ at zero bits of $m$ and $\tau-u_i$ at one bits. The cut inequalities for this translate are $S_m(x)\ge1-\tau+S_m^\tau(u)$. Hence $S_m^\tau(u)\le\tau$ for every missing $m$. For each distinct pair $m,m'$ the sum of these two quantities is at least $\tau$ times their Hamming distance, with a strictly positive additional term at every agreeing position since $0<u_i<\tau$. Distance at least two and $d>2$ give a contradiction.

Even for one common facet, $\tau>2/(2d-1)$ is impossible with just one extra copy. Choose a coordinate $i$ differing for two missing corners. Choose $s$ strictly between $2/(2d-1)$ and $\min(\tau,1/(d-1))$. For each of the two corners take the point on the simplex of its neighbors with coordinate distances $s$ except for distance $1-(d-1)s$ at $i$. Every distance is below $\tau$. These two points differ by $2(d-1)s-1>1-s>1-\tau$ at $i$, so the single additional copy cannot contain both.

**Construction.** Set $\tau=2/(2d-1)<1/4$. Use the same reserved copies $\tau v+(1-\tau)H$ as before. The nearest-missing-corner proof still works whenever the largest coordinate distance $Q$ from that corner is at least $\tau$. Indeed the rounding case uses only $\tau\le1/4$. In the neighbor case an unchanged-coordinate comparison at distance $k\ge3$ uses $k/2+Q\ge1+k\tau$, and at distance two uses $3/2\ge1+2\tau$. For a changed coordinate the estimate is $k/2\ge1+(k-2)\tau$. Thus only points having all distances below $\tau$ from some missing $m$ need further coverage. All those distances are at least $1-(d-1)\tau=\tau/2$ since their sum is at least one.

Group missing corners by one coordinate. Reflect it to zero for the group under consideration and take it as coordinate one. Use the translate with
$$
u_1=-(d-3)\tau/2,\qquad u_j=\tau/2\quad(j>1).
$$
The coordinate bounds hold on the needed points because all distances are between $\tau/2$ and $\tau$, and $1-\tau+u_1\ge\tau$. For each missing corner in the group $S_m^\tau(u)=\tau$, so its cut is automatic. For a missing corner in the opposite group the required bound is $S_{m'}(x)\ge1+(d-2)\tau$. At least two positions differ from the nearby missing corner. Their contributions are at least $1-\tau$ each and the remaining positions contribute at least $\tau/2$ each. The sum is sufficient since $\tau\le2/(d+2)$. This proves the construction with one copy per nonempty group. Choosing the common coordinate when available completes the proof.

## One missing corner and one extra copy

Let $H=[0,1]^d\cap\{\sum x_i\ge1\}$ and use $2^d$ translates of a common positive homothet. The optimal scale in dimensions three and four is respectively
$$
14/23\quad\text{and}\quad3/5 .
$$
For every $d\ge4$ an upper bound is
$$
s_d=\frac{4d-6+4/(d-2)}{7d-11+6/(d-2)} .
$$
The one missing vertex may be any corner by symmetry. The question here fixes the convex hull, not just the set of retained cube vertices.

**Common reductions.** Write $s$ for the scale and $t=1-s$. We may suppose $s$ is arbitrarily close to the proposed lower bound from below, since a copy can be enlarged about a point of itself. Choose one reserved translate for each nonzero vertex. Its coordinate widths are $s<1$, so these copies are distinct. Index the vertex by its set $S$ of one-bits. In a reserved copy $u+sH$ one may decrease $u_i$ to $t$ for $i\in S$, without losing any covered point of the cube. Each upper endpoint stays at one and the required coordinate sum only decreases. For $i\notin S$ write $u_i=-a_{S,i}$ with $a_{S,i}\ge0$. Its remaining conditions on cube points are
$$
x_i\ge t\ (i\in S),\quad x_i\le s-a_{S,i}\ (i\notin S),
\qquad \sum x_i\ge s+|S|t-\sum_{i\notin S} a_{S,i}.
$$
Let $w+sH$ be the extra copy. It must cover every point of $H$ with all coordinates below $t$. In particular $\sum w_i\le t$ by taking the equal-coordinate point of sum one. All test points below with strict lower constraints can be chosen with arbitrarily small positive slack. We state the resulting weak inequalities after passing to the limit.

**Dimension three.** Choose $i$ with $w_i$ least, and let $j,k$ be the other coordinates. A point with coordinates $i,j$ just above $s$ and coordinate $k$ zero cannot be in the extra copy. If $w_i\le0$ this follows at coordinate $i$, and otherwise $w_k>0$. Only the copy for $\{i,j\}$ can cover it. Its cut forces $a_{\{i,j\},k}\ge 2-3s$. Now take the three coordinates just above
$$
s+t/3,\qquad s,\qquad s-(2-3s),
$$
in that order. The first excludes the extra copy, the first two force the reserved index to contain $i,j$, and the third excludes the pair. The full vertex requires $3s+t/3-(2-3s)\ge s+3t$, or $s\ge14/23$.

At $s=14/23$ take each singleton and the full copy with zero shifts on their zero-bits. Use shift $a=2-3s$ for each pair and $w_i=t/3$ for the extra copy. Order the point coordinates decreasingly. If all are below $t$, all are at least $1-2t\ge t/3$ and the extra copy works. If the largest is at least $t$ but the second is at most $s$, a singleton works. If two exceed $s$ and the third is at most $s-a$, take their pair. In the remaining case all three exceed $s-a\ge t$. If the largest is at most $s+t/3$ the extra copy works, and otherwise the sum is at least $3s+t/3-a=s+3t$. The full copy works.

**Lower bound in dimension four.** Now $t>1/3$, so for each coordinate the extra copy must cover a point of sum one having that coordinate zero and all others $1/3$. Hence every $w_i\le0$. Put $a=(2-3s)/2$. Every pair $S$ must cover the point with its two entries just above $s$ and the others zero. Its two shifts sum to at least $2a$. Write $b_l$ for the shift at the missing coordinate of the triple omitting $l$.

For a pair with complement $\{k,l\}$ choose the notation so that $a_{S,k}\ge a$. Take the two high entries just above $s$, coordinate $k$ just above $s-a$, and $l$ zero. Only the triple omitting $l$ can cover it, which implies $b_l\ge3-5s+a\ge a$. This applies to every complement pair, so at least three of the four $b_l$ are at least $a$. Choose a pair $S$ whose complementary indices both have that property. Take its two high entries just above $s$ and both other entries just above $s-a$. One of the shifts of $S$ excludes the pair, and the two triple shifts exclude both triples. The full copy requires
$$
4s-2a\ge s+4t ,
$$
giving $s\ge3/5$.

**Construction in every dimension at least four.** Take $s=s_d$ and set
$$
a=(2-3s)/(d-2),\qquad b=(3-5s+a)/(d-3).
$$
Then $4/7<s\le3/5$, $0<b\le a\le2s-1$ and $2b=7s-4$ by substitution. Give each pair shift $a$ on every zero-bit and each triple shift $b$ on every zero-bit. All other shifts are zero and $w=0$.

If no coordinate exceeds $s$, the extra copy works. If exactly one exceeds $s$, use its singleton. Otherwise order the coordinates decreasingly. If $x_3\le s-a$, use the first pair, whose sum threshold is $2s$. If $x_3>s-a$ and $x_4\le s-b$, take the first triple. Its sum threshold is $3s-a$, and $x_3\ge t$. If $x_4>s-b$, the first four coordinates sum to at least $4s-2b=s+4t$. Use their copy, adjoining all subsequent indices with coordinate above $s$. Each such index adds at least $t$ to the sum. This covers the entire hull and gives equality for $d=4$.

## A dimension-dependent bound and an exact restricted optimum

For the one-corner hull let $\sigma_d$ denote the optimal scale. For all $d\ge4$,
$$
\frac12+\frac{d-1}{2(2d^2-5d+5)}
\le \sigma_d\le \frac12+\frac1{2(d+1)} .
$$
The upper endpoint is optimal if in each reserved copy the shifts at its zero-bits are equal. They may differ between copies. More generally, if the spread within each copy is at most $\epsilon$, the scale is at least
$$
\frac12+\frac{1/2-(d-2)\epsilon}{d+1}.
$$

**Construction.** Set $h=1/(2(d+1))$, $s=1/2+h$, $t=1-s$ and $w=0$. Set the zero-bit shifts to zero for singletons and to $h$ for all larger sets. If all entries are at most $s$, use the extra copy. If exactly one exceeds $s$, use its singleton. Otherwise take $S$ to consist of all coordinates exceeding $1/2$. The sum exceeds $|S|/2+2h=s+|S|t-(d-|S|)h$, and all the interval conditions hold.

**Obstruction.** Suppose $s$ is below the constructed scale. Every $w_i\le0$ by the sum-one point with coordinate $i$ zero and the others $1/(d-1)<t$. Thus two entries just above $s$ exclude the extra copy. With all others zero, the corresponding pair $P$ is the only possible reserved set. This already requires $s\ge t$. Write $h=s-1/2$. Then
$$
\sum_{i\notin P}a_{P,i}\ge1/2-3h,\qquad a_{P,i}\le2h .
$$
For the second inequality add one coordinate just below $t$, which cannot be a one-bit. Select a largest shift $a$ of this pair and its index $i$. Put that coordinate just above $s-a\ge t$, keeping only the original pair high. This excludes $P$ and forces the triple $P\cup\{i\}$. Its total shift is at least $1/2-5h+a$. Every remaining shift of the triple is at most $2h$ by testing one further coordinate just below $t$. It follows that
$$
2h(d-3)\ge1/2-5h+(1/2-3h)/(d-2).
$$
Rearrangement proves the unrestricted lower bound.

For the spread estimate suppose $1/2>(d+1)h+(d-2)\epsilon$. We show inductively that for every $S$ of size $k\ge2$ every zero-bit shift exceeds $h$, with impossibility at $k=d$. Put two entries of $S$ just above $s$, the remaining entries of $S$ just above $1/2$ and all other entries zero. Only subsets of $S$ containing the first pair can work. A proper subset misses a coordinate above $1/2$ and its shift at that coordinate exceeds $h$ by induction. Thus $S$ itself must work. Passing to the limit gives
$$
\sum_{i\notin S}a_{S,i}\ge1/2-(k+1)h>(d-k)(h+\epsilon).
$$
For $k<d$ the spread assumption gives the desired assertion, including the base case. For $k=d$ the empty sum yields a contradiction. The argument requires no symmetry of the extra copy.

## An exact finite optimization and a stronger lower bound

For the one-corner hull in dimension $d\ge5$, put $n=d-2$. Then
$$
\sigma_d\ge\frac12+\frac1{2(d+1+n(n-1)^2/(n+1)^2)} .
$$
The term $n(n-1)^2/(n+1)^2$ improves on $n(n-1)/(n+1)$ in the earlier obstruction. In dimension five one may replace it by $21/34$, giving $\sigma_5\ge259/450$. There is also an exact finite optimization over rational polytopes, with no symmetry assumption on the shifts.

### A test indexed by two forced coordinates

Work between the previous lower and upper scales, with $s=1/2+h$, $t=1-s$ and $z=1/(2h)-(d+1)\ge0$. Index shifts now by the set $A$ of zero coordinates of a reserved vertex. For $|A|\le n$ write
$$
a_{A^c,i}=h(1+b_{A,i})\quad(i\in A),\qquad B_A=\sum_{i\in A} b_{A,i}.
$$
Each $b_{A,i}$ lies in $[-1,1]$. Indeed setting the coordinates in $A^c$ just above $s$, coordinate $i$ just below $t$ and the other entries zero forces that reserved copy. The extra translate cannot help by the earlier bound on its translation vector. This gives $a_{A^c,i}\le2h$.

Choose any two labels $P$, put $U=P^c$, and partition $U=A\cup T$ disjointly. For every nonempty $X\subseteq T$ choose one index $i(X)\in X$. Define
$$
v_i=\min_{X:\ i(X)=i} b_{A\cup X,i}\qquad(i\in T).
$$
Each minimum has a singleton term. The exact test is to impose for all these choices
$$
B_A\ge z+\sum_{i\in T}v_i .
$$
For $T$ empty the sum is zero. All pairs $P$ must use the same array $b$.

**Necessity.** Set the two coordinates of $P$ just above $s$, the entries of $A$ to zero and the entries of $T$ just above $1/2-hv_i$. These are cube points of sum greater than one for sufficiently small positive slack. The one coordinates of a possible reserved vertex must include $P$ and avoid $A$. Omitting a nonempty set $X$ from $T$ would violate the upper bound at $i(X)$. Thus the vertex with zeros exactly $A$ is forced. Its sum test in the limit gives the displayed inequality.

**Sufficiency.** Take the extra translation zero and the singleton shifts zero. They cover points with at most one coordinate above $s$. Otherwise choose two such coordinates as $P$. Let $T$ consist of all remaining coordinates at least $t$ and $A$ of the rest. For the vertex with one set $P\cup T$ all coordinate conditions hold. If removing a nonempty subset $X$ of $T$ still gives a vertex meeting the coordinate conditions, then its sum test follows from the bound below.
$$
\sum_i x_i\ge2s+|T|t>s+(1+|T|)t .
$$
Here the new vertex has at most $1+|T|$ ones and its shifts are nonnegative. Otherwise, for every nonempty $X$, failure must occur at some $i(X)\in X$, since all coordinates of $A$ are strictly below every applicable cap. It follows that $x_i>1/2-hv_i$ on $T$. The displayed test therefore guarantees the sum condition at $P\cup T$. This proves sufficiency. In particular no monotonicity of the caps under changes of the reserved vertex was assumed.

Maximize $z$ subject to the test, $z\ge0$ and the box restrictions on $b$. Each sum of minima is a minimum of finitely many linear forms, so the inequalities describe a finite union of closed rational polytopes. Boundedness follows from $z\le n$ by the empty choice of $T$. The zero array works for $z=0$. For a maximizer $z_*$ the scale is $1/2+1/(2(d+1+z_*))$, a rational number. Indeed necessity bounds the improvement over the known construction, while sufficiency works at every feasible $z$ since the constructed caps and singleton comparison require only $s>t$. This is a finite characterization without a claim of polynomial running time.

### Averaging the test

Fix $P$. Let $D_a$ be the average of $a-B_A$ over the $a$-element subsets of $U$. These numbers are nonnegative and $D_0=0$. For $j=n-a$,
$$
D_a\le a-j-z+\sum_{k=1}^j\binom jk\frac{D_{a+k}}{a+k}.
$$
Indeed for each nonempty $X$ choose an index maximizing $b_{A\cup X,i}$ over $i\in X$. The loss $1-v_i$ is a maximum of nonnegative losses and thus at most their sum. Consequently
$$
\sum_{i\in T}(1-v_i)\le
\sum_{\varnothing\ne X\subseteq T}\frac1{|X|}
\sum_{i\in X}(1-b_{A\cup X,i}).
$$
Averaging over $A$ and then over $X$ of fixed size $k$ makes the union uniform and the marked coordinate uniform in the union, proving the recurrence.

The first three steps give
$$
\begin{aligned}
D_n&\le n-z,\\
D_{n-1}&\le n-1-(1+1/n)z,\\
D_{n-2}&\le n-1-\frac{(n+1)^2}{n(n-1)}z .
\end{aligned}
$$
Nonnegativity proves the stated bound. For $n=3$ the final step gives
$$
0\le-3-z+3D_1+3D_2/2+D_3/3\le7-34z/3 ,
$$
as claimed.

## A sharper obstruction in dimension five

For one deleted corner the scale satisfies
$$
71/122\le\sigma_5\le7/12.
$$
The new lower bound comes from the exact value of a relaxation on three coordinates. We impose compatibility across different triples only for the signs of the five singleton shifts.

**Proof.** Here $n=3$. Among the five numbers $b_{\{i\},i}$ choose three that are all nonnegative or all nonpositive. Take their labels as $U$ and the remaining two as $P$. On these three labels the preceding test has twelve variables in $[-1,1]$. At each label the four entries are those for the singleton, for each pair containing the label in order of increasing other label, and for the triple. The following finite assertion treats both weak sign conditions:
$$
z\le 1/10 .
$$
Since the scale is $1/2+1/(2(6+z))$, this implies the claimed bound.

### An integer verification of the finite assertion

Label the three elements from zero. Fix any weakly increasing order of the four entries at each label, breaking ties arbitrarily. For each subset $A$ and each choice of one marked element of every nonempty subset of its complement, use the first eligible entry in the specified order for each minimum. There are 34 tests before removing repetitions. Indeed, for complement sizes zero to three the numbers including choices of $A$ are $1,3,6,24$. Every test is now a linear inequality with integer coefficients.

Start with the nine adjacent order inequalities, the three singleton sign inequalities, the 34 tests and the 24 box inequalities. Write each left side as a row of twelve variable coefficients followed by the coefficient of $z$ and the constant, with the convention that the row is nonnegative. The verifier removes duplicate rows. Of the $24^3$ order triples retain the lexicographically first member of every orbit under the six permutations of labels. When relabeling, the two pair slots at a label interchange if the order of the two other labels reverses. There are 2312 representatives per sign.

For each representative form a nonnegative integer combination of its original rows with sum
$$
(0,\ldots,0,-a,b),\qquad a>0,\qquad 0\le10b\le a .
$$
This is a certificate for the closed region, including ties. Triple-Checks.py finds the multipliers using a simplex dictionary starting at the origin. A pivot search is used only to find the multipliers. The program then checks the displayed identity directly with integers on the original inequalities. It verifies 4624 identities. Thus neither a floating point solver nor a nondegeneracy assumption is needed.

### Sharpness of the restricted test

The following two arrays, in the slot order above, attain $z=1/10$ separately on one triple:
$$
\frac1{20}\begin{pmatrix}
7&-9&-9&19\\7&-9&7&3\\0&14&14&-20
\end{pmatrix},
\qquad
\frac1{30}\begin{pmatrix}
0&-26&-16&30\\-3&13&13&-11\\0&8&20&-16
\end{pmatrix}.
$$
Direct substitution into the 34 tests checks both arrays. The first has nonnegative singletons and the second has nonpositive singletons. An actual covering would have to use the same singleton and pair entries across all choices of three labels. Neither array by itself certifies such compatibility.

## Coupling the ten triples in dimension five

**Theorem.** For one missing corner and the same number of translates as above,
$$
113/194\le \sigma_5\le 7/12 .
$$
The improvement uses the common singleton and pair shifts. It gives no equality claim at either endpoint.

Assume $z>1/16$. Hold the right-hand threshold at $1/16$ instead. All 34 inequalities on each of the ten triples now have strict slack. Multiplying all entries by a common factor just below one preserves this slack and makes the box constraints strict. Minima are continuous, so we may perturb the common array in an open ball. Make all five singleton shifts distinct and all four slots at each label of each triple distinct, avoiding finitely many proper hyperplanes. Relabel the coordinates by increasing singleton shift. On each triple the selected order, the singleton comparisons, the box constraints and the tests are now strict. This argument is the reason that touching intervals may be discarded.

### Projecting each ordered region

Use the four slots and 34 linear tests just described, without the sign constraints. Bound $z$ first without ordering the three singleton values. Enumerate the 2312 representatives, discarding any region certified to have $z\le1/16$. Restore every labeling of the surviving regions, add the two comparisons of consecutive singleton values and apply the same bound again. The relabeling acts on the two pair slots as well as on the three labels. The program checks coverage of all $24^3$ orders.

For each surviving order form a box in the following 45 linear quantities. Write $s_i=b_{\{i\},i}$ and $p_{ij}=b_{\{i,j\},i}$. Take the three $s_i$. For each $i<j$ take $p_{ij},p_{ji}$ and the sum and difference of every two of
$$
s_i,\quad s_j,\quad p_{ij},\quad p_{ji}.
$$
Each difference uses the displayed order. These labels are consistent across triples because the singleton ordering is global.

To bound a field $\ell$, use a new variable $0\le\rho\le1$. Write each test as $16L\ge\rho$, where $L$ is the left side minus the selected sum of minima. Impose $|b_{A,i}|\le\rho$ and keep the order constraints. An upper bound $B_\pm$ on $3\rho\pm\ell$ gives
$$
3-B_-\le\ell\le B_+-3
$$
at $\rho=1$. In both the initial filtering and this projection the only certificate used for an upper bound is an integer identity. For objective vector $v$ the program verifies that a nonnegative integer combination of original rows, including nonnegativity of the last variable, is $(-av,b)$ with $a>0$, the last coordinate denoting the constant. This proves the bound $b/a$ even if the search for coefficients were to return a nonoptimal multiplier. The simplex dictionary serves to find such combinations. No rounding of endpoints is used.

### Incompatibility

There are 554 boxes after projection and removal of empty interiors. On two different triples demand strict overlap on every field with a common label. Indeed an open ball of common feasible arrays would allow each such nonconstant linear functional to vary in a nonempty open interval. Only necessity is used.

Start with the full list at each triple. Select the unassigned triple with shortest surviving list, breaking ties in lexicographic order. For each choice from that list, delete incompatible boxes on all other unassigned triples and recurse unless some list has become empty. Each putative common array survives on a branch by induction. Compatibility-Checks.py implements this enumeration with sets stored as bit vectors. The numbers of recursive calls at depths zero through four are $1,241,381,68,16$ respectively. There are no deeper calls. This contradicts the strict feasible array. Substitution of $z\le1/16$ into $1/2+1/(2(6+z))$ gives the result.

## A common threshold on selected triples

**Theorem.** For one missing corner in dimension five the scale satisfies
$$
127/218\le\sigma_5\le 7/12 .
$$
In particular the width of this interval is $1/1308$. The following certificate uses the coupling between different triples. It makes no assertion of sharpness.

Use the ordering and projection argument with threshold $1/18$. In the auxiliary projection replace $16L\ge\rho$ by $18L\ge\rho$. All strict-slack arguments carry over. The fields depend on the globally ordered singleton indices, including the orientation of differences. The verifier constructs all 45 distinct field labels, restores all orders under relabeling and retains 648 boxes with open interior in every field. The pairwise overlap test alone does not complete this comparison.

After each assignment at depths three and higher, form the union of the original linear systems on the assigned triples. A local slot for subset $A$ and member $i$ is a single global variable indexed by $(A,i)$, where the labels are mapped to their actual positions among the five. Thus singleton and pair entries are identified, while entries belonging to different three-element sets are separate. Keep one common $z$, the local order constraints, the singleton comparisons and all original box bounds. Duplicate rows may be removed. A globally feasible open array must satisfy this system at every stage.

As in the single-triple test, discard a branch only when an integer combination of original inequalities with nonnegative coefficients, including $z\ge0$, gives
$$
-az+b\ge0,\qquad a>0,\qquad 18b\le a .
$$
The program verifies all coefficients of the identity after lifting the rows. Consequently the pivot procedure needs no numerical tolerances or optimality criterion for the conclusion. An unsuccessful bound leaves the branch available. In particular an outer box with interior is never treated as proof of joint feasibility.

Joint-Checks.py counts a node on entry, before applying this joint test. With the same shortest-list rule the visit counts at depths zero through four are $1,284,943,1127,254$ and all later counts vanish. Thus no common array with $z>1/18$ survives. Inserting $1/18$ in the decreasing function $1/2+1/(2(6+z))$ gives $127/218$.

The weaker threshold $1/17$ can already be excluded by the original overlap test without combined multipliers. In Overlap-Checks.py the 586 open boxes give visit counts $1,245,595,432,327,8,8$ and no deeper branch. This separate check yields $60/103$ and illustrates where the joint constraints enter.

## Eliminating the last layer of shifts

The finite optimization has an exact reduction in every dimension $d\ge5$. With $n=d-2$ it is enough to optimize over the entries for $1\le |A|<n$ and the scalar $z\ge0$. This removes $n\binom{d}{n}$ variables. In dimension five the number of shift variables falls from 55 to 25. The scalar $z$ is retained in both counts. In particular, one need not choose any order among the terminal shifts to decide whether the preceding layers extend.

**Proposition.** Keep the box restrictions and fix all shifts below the last layer. Work separately on each $n$-element set $U$. Initialize $c_i=1$ for $i\in U$. For each proper subset $A$ of $U$ put $T=U\setminus A$ and $R=B_A-z$.

If $T=\{i\}$, impose the cap $c_i\leftarrow\min(c_i,R)$. Otherwise assign one member to each nonempty proper subset of $T$, in all possible ways. For a given assignment let $a_i$ be the minimum of $b_{A\cup X,i}$ over the proper subsets $X$ assigned to $i$, and put $S=\sum_{i\in T}a_i$. Each minimum includes the singleton. For $S\le R$ do nothing. For $S>R$ impose for every $i\in T$ the cap
$$
c_i\leftarrow\min(c_i,a_i+R-S).
$$
All caps for a given $U$ are accumulated. Extension is possible if and only if every $U$ passes both tests
$$
\min_{i\in U}c_i\ge-1,\qquad \sum_{i\in U}c_i\ge z .
$$
In that event the caps themselves give the coordinatewise greatest extension.

**Proof.** Denote the terminal entries on $U$ by $t_i=b_{U,i}$. The only test with a positive coefficient of a terminal entry is $\sum t_i\ge z$ from $A=U$. In a test with $|T|\ge2$, assigning the remaining set $T$ to $i$ changes $S$ to $S-a_i+\min(a_i,t_i)$. This is at most $R$ for every $t_i$ when $S\le R$. When $S>R$ it is at most $R$ exactly when $t_i\le a_i+R-S$. For a singleton $T$ the original test reads $t_i\le R$. This derives every cap in both directions. The box lower bounds and the one sum condition can hold under the caps precisely when they hold at their coordinatewise maximum. Different terminal sets use disjoint terminal variables.

For $A=\varnothing$ the rule simplifies further. Necessarily $S\le-z$ for every proper-subset assignment. Otherwise the caps imply
$$
\sum_{i\in U}t_i\le -(n-1)S-nz<-z\le z,
$$
a contradiction. Conversely if $S\le-z$, this assignment imposes no cap. This argument includes $z=0$ and does not require distinct shifts.

### An explicit test on triples

In dimension five retain only $s_i=b_{\{i\},i}$ and $p_{ij}=b_{\{i,j\},i}$. On each triple $U$ assign every pair to one of its two endpoints. For each of the eight assignments take at each vertex $i$ the minimum of $s_i$ and the entries $p_{ij}$ assigned to it. The sum of the three minima must be at most $-z$.

Initialize $c_i=\min(1,p_{jk}+p_{kj}-z)$ for $\{i,j,k\}=U$. For each choice of $i$, if $p_{ji}+p_{ki}>s_i-z$, reduce $c_j$ to at most $s_i-z-p_{ki}$ and $c_k$ to at most $s_i-z-p_{ji}$. At equality neither reduction is required. Test the three final caps as above. These are all the conditions by the proposition. They amount to an exact test in the shared singleton and pair variables, independent of the certificate for the numerical lower bound.

## Covering literature

The general rationality and attainment results for rational polytopes of [Liu, He and Wu](https://doi.org/10.3390/math14234364) provide background for this covering problem. The exact numerical comparisons here require additional geometric arguments.

## Consistent pair choices on the five labels

**Theorem.** For the convex hull of all but one vertex of the five-dimensional unit cube and thirty-two translates the optimal common scale is $7/12$. The proof of the lower estimate uses the following finite rational certificate. Use the exact optimization above with $n=3$. Write $z_0=0$. We will exclude $z>z_0$. The upper construction still has scale $7/12$.

### An open array and a smaller collection of local systems

Suppose $z>z_0$ were feasible. Replace it by $z_0$ in the original tests, keeping the coordinates fixed. All tests indexed by marks are now strict. Contract the shifts together by a factor sufficiently close to one and perturb in an open ball, making all box tests strict as well. Relabel the five coordinates in strictly increasing order of the singleton entries $s_i$. Exclude the finitely many proper hyperplanes giving ties in the following choices, including the comparisons involving $z_0$. This reasoning is valid even for $z_0=0$ because the original slack was strictly positive.

Consider an ordered triple, and write $t_i$ for the terminal entry at $i$ in this triple. For each of its pairs $i<j$ choose one of three labels using this rule in order.

- Label zero requires $p_{ij}>s_i$.
- Label one requires $p_{ij}<s_i$ and $p_{ji}>s_j$.
- Label two requires $p_{ij}<s_i$ and $p_{ji}<s_j$.

The same pair has exactly the same label in every triple which uses it. In the empty-set test of the elimination argument a pair of the first two kinds can always be sent to an endpoint where it does not lower a minimum. Changing an arbitrary assignment to this one can only increase the sum of minima. It is enough to enumerate both orientations for the pairs of label two. At a vertex incident to two such pairs choose the order of the two corresponding entries. This determines all the minima in the reduced test.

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

### Exact exclusion

Replacing signs by weak inequalities produces 320 local systems before solving. For a check on this count, zero, one, two and three pairs of label two give $8,12,12,8$ choices respectively including the orders of two incident entries. There are eight singleton branch choices. The first bound on $z$ retains 59 systems. Use the 45 fields of the projection proof above. For each oriented field $f$ take $z=0$, replace $|x_i|\le1$ by $|x_i|\le\rho$ on every shift, impose $0\le\rho\le1$, and bound $3\rho+f$. Both signs are used. Substitution of $\rho=1$ gives the required bound on $f$. The origin is feasible, so two projected open intervals can be disjoint only if a zero endpoint forces opposite signs. The projected box count after deleting any with an empty open interval is 59.

Require both strict overlap on common fields and equality of the pair labels. Before branching, delete any option on an unassigned triple if some other unassigned triple has no compatible option. Repeat until no further deletion occurs. A common array retains a compatible option everywhere by induction. Choose the unassigned triple with the shortest remaining list as before. At depth three or greater also bound the common $z$ on the joint system of the triples already chosen, identifying shared slots by the underlying subset and its member. Discard only on an upper certificate at most $z_0$. This includes the last level if reached. Every exclusion preserves the implication from a putative open common array to a surviving branch.

For clarity, with variables $x$ consisting of all the distinct shifts and the scalar $z$ (or the auxiliary scalar for projection), each row reads $r\cdot x+b\ge0$. For a target $w$ the verifier obtains a nonnegative integer combination of the original rows and the final scalar nonnegativity row, then checks the exact coefficient vector and constant
$$
(-d w,\ B),\qquad d>0 .
$$
It follows that $w\cdot x\le B/d$. The construction uses integer pivots, but validity of the upper bounds uses only these identities. In particular a stationary tableau without verified multipliers would not suffice.

The visit counts, including the root and counting each call before its tests, are
$$
1,\ 59,\ 563,\ 1576,\ 979,\ 56,\ 9 .
$$
The search stops before depth seven. Thus $z\le z_0$. Equality at $z=0$ is feasible by setting every shift variable $b$ to zero. Thus $\sigma_5=1/2+1/(2\cdot6)=7/12$. The file Reduced-Checks.py performs the entire exclusion with integer and rational arithmetic. This result concerns one missing corner with one extra copy. Other deletion patterns use separate tests.

### An integer verification without optimization

A second program, Dual-Checks.py, reads Triple-Dual.json. It does not import the optimizer. It constructs each original branch row as a signed sum of individual slots. It takes a different route to the compatibility graph, checking just the signs actually used in exclusions. The generic array may also be taken off the finitely many hyperplanes on which a field vanishes. Thus a nonzero field certified nonpositive at threshold zero is strictly negative there. Oppositely signed certificates on the same field exclude joint feasibility on the open ball.

For each local or joint rejection the checker adds positive integer multiples of available rows and verifies that the only surviving coefficient is strictly negative on $z$. For each certified field sign it removes $z$ and checks that the sum is a strictly negative multiple of the listed field. The box rows are unnecessary in these identities. At a zero objective bound positive constant terms cannot occur in a nonnegative combination. In a projected bound of three, the only positive constant comes from $1-\rho$, with coefficient three times the target multiplier. The remaining coefficient of $\rho$ is then already exact. All other rows carrying a positive $\rho$ coefficient are absent.

The data use labels zero through four. A variable for subset $A$ with distinguished member $i$ has identifier
$$
1+i+5\sum_{j\in A}2^j .
$$
Identifier 1000 denotes $z$. Each row starts with its positive integer multiplier and lists the signed identifiers of its terms. Local systems use labels zero through two. The checker substitutes the actual labels for every triple, validates all stored rejections, and repeats the exhaustive search by ordinary set intersection. A surviving complete assignment raises an error. The two programs have a shared mathematical reduction but different arithmetic and search implementations. Neither uses floating-point feasibility decisions.

## An independent check using strict orders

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

## A lower bound in higher dimensions from random thresholds

Continue with the one-corner hull, the reserved translations and the exact finite test. Put $n=d-2$ and $q=n-z$. Thus at a feasible setting of the test the scale is
$$
s=\frac12+\frac1{2(2d-1-q)} .
$$
The following estimates hold for every feasible array. In particular they hold at the optimal scale. The bounds do not assume that different copies use equal shifts.

**Theorem.** For every integer $1\le j\le n$,
$$
q\ge j-2\left(\left(1+\frac{q}{2(n-j+1)}\right)^j-1\right).
$$
Consequently, as $n$ tends to infinity,
$$
q\ge(1-o(1))\sqrt{n\log n}.
$$
In this estimate the logarithm is natural. In dimension six a separate rational bound gives
$$
434/773\le \sigma_6\le4/7 .
$$

### A uniform budget on each set

Fix one pair of forced coordinates and use its complement $U$. Write
$$
l_{Y,i}=1-b_{Y,i},\qquad L_Y=\sum_{i\in Y} l_{Y,i}
$$
for $Y\subseteq U$. Each entry lies in $[0,2]$. If $T=U\setminus A$ has size $j$, the marking test says, for every allowed marking,
$$
L_A+2j\le q+\sum_{i\in T}\max_{X:\ i(X)=i} l_{A\cup X,i} .
$$
Each maximum is at most two, so $L_A\le q$ for every $A$, including $U$. This is a bound on individual arrays of losses before averaging.

### Simultaneous marking

Take $T$ uniformly among the $j$-subsets and, conditionally on $T$, choose independent thresholds $u_i$ uniform on $[0,2]$ for $i\in T$. In a nonempty $X\subseteq T$ mark any $i$ with $l_{A\cup X,i}\le u_i$ if one exists. Otherwise call $X$ a failure and mark any index of $X$. For a given $i$ the maximum cost is at most $u_i$ unless a failure was assigned there. Even then the extra cost is at most two. Thus the sum of maxima is bounded by $\sum u_i$ plus twice the number of failures. No independence among failures is used.

For fixed $A,X$ the probability of failure is $\prod_{i\in X}(l_{A\cup X,i}/2)$. For a uniform $k$-subset $X$ of the random $T$, conditional on $Y=A\cup X$, the set $X$ is a uniform $k$-subset of $Y$, which has size $n-j+k$. This follows by counting the decompositions into $A,X$ and $U\setminus Y$. The mean product is at most
$$
\left(\frac{L_Y}{2(n-j+k)}\right)^k .
$$
Indeed replacing two nonnegative entries by their average preserves the sum and increases the elementary symmetric polynomial weakly. Iteratively average a largest and a smallest entry. The variance decreases by half their squared difference in unnormalized units, so the entries converge to the constant list. This proves the mean-product inequality.

Average the marking bound and use $L_A\ge0$. The expected number of failures is at most
$$
\sum_{k=1}^j\binom jk\left(\frac{q}{2(n-j+k)}\right)^k
\le\left(1+\frac q{2(n-j+1)}\right)^j-1 .
$$
As the mean threshold sum is $j$, this proves the first assertion. For the asymptotic conclusion choose $j=\lfloor\sqrt{n\log n}\rfloor$. If $q\le(1-\epsilon)\sqrt{n\log n}$ along a subsequence for fixed $0<\epsilon<1$, the last power is at most $n^{(1-\epsilon)/2+o(1)}=o(j)$. The first assertion would then force $q\ge j-o(j)$, a contradiction.

### A rational calculation for six dimensions

Use the earlier averaging recurrence with the same $q$. Define affine functions
$$
F_0(q)=q,\qquad
F_j(q)=q-2j+\sum_{k=1}^j\binom jk\frac{F_{j-k}(q)}{n-j+k}.
$$
Induction gives $0\le D_{n-j}\le F_j(q)$, even at $j=n$. For $n=4$, $F_4$ is strictly increasing and vanishes at $272/95$. Thus $q\ge272/95$ and substitution in the scale formula gives $434/773$. The zero array has $z=0$ and hence scale $4/7$. A stronger lower bound follows below. Neither calculation is a classification of optimum shifts in dimension six.

## Paying only the smallest threshold excess

In the notation of the random marking argument, every feasible array satisfies
$$
q\ge j-2\sum_{k=1}^j\frac{\binom jk}{k+1}
   \left(\frac{q}{2(n-j+k)}\right)^k,\qquad 1\le j\le n .
$$
In particular, using natural logarithms,
$$
\liminf_{n\to\infty}
 \left(\frac{q^2}{n}-\log n-\log\log n\right)
 \ge -2-2\log 2 .
$$
The statement is uniform over feasible arrays. It applies to an infimum by passage to a limit.

For a failed set $X$ of size $k$, choose an index minimizing $l_{A\cup X,i}-u_i$. On successful sets keep the earlier rule. The sum of the maxima is bounded by the sum of the thresholds plus the sum of these minimum excesses over failures. For a coordinate receiving several marks the positive part of a maximum is at most the sum of the positive parts. Conditional on failure for this one $X$, the excesses are independent uniforms on intervals $[0,l_{A\cup X,i}]$. A zero length makes failure impossible. The conditional mean of their minimum is at most
$$
\int_0^2 (1-v/2)^k\,dv=2/(k+1)
$$
by multiplying the tail probabilities. Conditioning separately for each summand and using the same elementary symmetric mean as before proves the finite inequality.

Fix $c<-2-2\log 2$ and write $Q=\sqrt{n(\log n+\log\log n+c)}$ for large $n$. Suppose $q\le Q$. Choose $j=\lfloor Q+2n/Q\rfloor$, so $j\le n$ eventually. Put $u=Q/(2(n-j+1))$. The subtracted quantity in the finite inequality is bounded by
$$
2\left(\frac{(1+u)^{j+1}-1}{(j+1)u}-1\right)
\le\frac{2e^{(j+1)u}}{(j+1)u}
$$
by integrating the binomial expansion. Since $Q^3/n^2=o(1)$,
$$
(j+1)u=\tfrac12(\log n+\log\log n+c)+1+o(1).
$$
Thus the subtraction is at most $(4e^{1+c/2}+o(1))\sqrt{n/\log n}$, whereas $j-Q=(2+o(1))\sqrt{n/\log n}$. This is a contradiction by the choice of $c$. Letting $c$ increase proves the limit bound. No matching family in high dimensions is asserted.

## A four-coordinate obstruction in dimension six

**Theorem.** For the hull with one corner removed,
$$
143/254<\sigma_6\le4/7.
$$
The upper bound uses the zero array. In the exact marking test it suffices to exclude $z=15/16$, since an array feasible at a larger value also passes this test. We work throughout at $z=15/16$.

### Sums on one set of four labels

Choose any four labels $U$ from the six. The other two labels are forced. Put $S_j=\sum_{Y\subseteq U,\ |Y|=j} B_Y$ and $w_i=b_{U,i}$. The tests with zero or one unforced choices give
$$
S_4\ge z,\quad B_{U\setminus\{i\}}\ge z+w_i,\quad S_3\ge4z+S_4.
$$
For $A=U\setminus\{i,j\}$ set $u_i=b_{A\cup\{i\},i}$ and similarly for $u_j$. Marking $\{i,j\}$ in the more favorable of the two ways gives
$$
B_A\ge z+u_i+u_j-p,\qquad
p=\min((u_i-w_i)_+,(u_j-w_j)_+).
$$
Let $G_A=1-(w_i+w_j)/2-p$. Since $u_i,u_j\le1$, we have $G_A\ge |w_i-w_j|/2$. Summation gives
$$
S_2\ge6(z-1)+S_3+\tfrac32 S_4+\sum_{|A|=2}G_A .
$$
Each entry of a triple occurs once among the $u$ terms. The averaging test with a singleton retained gives
$$
S_1\ge4z+S_2+S_3+S_4-16 .
$$
Indeed the averaged losses of the sets of sizes one, two and three in that marking, summed over the four retained singletons, are bounded by $12-S_2,12-S_3,4-S_4$, respectively.

We first show $S_1\ge1/8$. If $w_i+w_j\le2-z$ for every pair, then
$$
G_A\ge z-1+(w_i+w_j)/2 .
$$
This follows directly for $p=0$. If $p>0$, then $p\le(u_i+u_j-w_i-w_j)/2$. Thus $G_A\ge1-(u_i+u_j)/2$ and $2\ge B_A\ge z+(u_i+u_j+w_i+w_j)/2$, proving the same assertion. Summing gives $S_2\ge20z-12$. Otherwise choose a pair with $w_i+w_j>2-z$. Summing the absolute-difference bounds just on the four pairs crossing to the other two indices gives $\sum G_A\ge 2(w_i+w_j)-S_4>4-2z-S_4$. Thus $S_2>19z/2-2$. The smaller lower bound at the stated value of $z$ is $20z-12$. Substitution gives $S_1\ge30z-28=1/8$.

### Pairs with both entries negative

Call such pairs bad and put $c_A=-\max_{i\in A}b_{A,i}>0$ on them. Then $B_A\le-2c_A$. We claim
$$
G_A\ge (3z-2)/2+c_A .
$$
If $p=0$, use $u_i+u_j\le B_A-z$ and $w_i\le 2+u_j-z$, $w_j\le2+u_i-z$ from the triple tests. If $p>0$, the pair test gives $B_A\ge z+u_i-1$ and likewise for $u_j$, because the other marked entry is at least $-1$. Thus $G_A\ge1-(u_i+u_j)/2\ge z+2c_A$. This proves the claim.

For one bad pair, $B_A\ge z-2$ gives $c_A\le(2-z)/2=17/32$. For $j\ge2$ bad pairs, compare the lower bound on $S_2$ with $2(6-j)-2\sum c_A$. This yields
$$
3\sum c_A\le18-25z/2-(1+3z/2)j\le47/32.
$$
In every case $\sum c_A\le17/32$.

### Using the shared singleton entries

Sort the six singleton entries increasingly as $s_1,\ldots,s_6$. The first four have sum at least $1/8$. Hence $s_4>0$ and $3s_3+1\ge1/8$, so $s_3\ge-7/24$. Choose the last four labels for $U$. On this set mark every nonempty subset at a largest entry of its own array. The sum of the negative parts of the resulting four minima is bounded by the sum of the negative parts of all the selected entries. Singletons cost at most $7/24$ in total, pairs at most $17/32$, triples at most $4(1-z)/3$ since every triple sum is at least $z-1$, and the full set costs zero. But
$$
7/24+17/32+4(1-z)/3=29/32<z .
$$
This contradicts the marking test with empty retained set. The optimum is attained in the finite test by compactness, so $z_*<15/16$. Substitution into the scale formula proves the strict lower bound.

More generally a feasible array in dimension $d$ restricts to a test in dimension $d-1$ at $z-1$ whenever $z\ge1$. Delete one label, retain the same forced pair and mark every subset containing the deleted label there. Its minimum is at least $-1$ and all other minima are unchanged. Thus $q=n-z$ cannot decrease when passing from dimension six to larger dimensions, at the respective optima. If $z<1$ this comparison follows from the zero array in the smaller dimension. The four-coordinate proof uses the same singleton variables on overlapping choices of $U$. A relaxation with a separate array for each $U$ would not justify the last step.

## Selecting the marks in order of their full-set entries

**Theorem.** For the six-dimensional hull with one vertex removed,
$$
71/126<\sigma_6\le4/7 .
$$
The argument strengthens the four-coordinate obstruction by recovering losses in the singleton test. Use its notation, now at $z=7/8$. The zero array still proves the upper bound, and the scale corresponding to $7/8$ is $1/2+4/63=71/126$.

### A sharper singleton sum

On each $U$ sort the labels so that $w_1\le w_2\le w_3\le w_4$. For a triple $T$ write $R_T$ for the range of its entries. Set
$$
E=\sum_{j=1}^4(B_{U\setminus\{j\}}-z-w_j)\ge0,\qquad
H=3w_4+w_3-S_4 .
$$
In the test retaining one singleton, choose the largest available entry at every mark. Relative to uniform averaging over the available entries this saves, in the sum of the losses over the four retained singletons, exactly $R_T$ for each triple and $H$ for the full set. Indeed for a triple with sorted entries $a\le b\le c$ the three maxima sum to $b+2c$ instead of $a+b+c$. The full set gives $3w_4+w_3$. The loss of a minimum from one is at most the sum of the individual losses from one, so
$$
S_1\ge4z+S_2+S_3+S_4-16+\sum_T R_T+H .
$$

For each pair $A=U\setminus\{i,j\}$, $i>j$, use $p_A$ for the smaller loss in the pair test. We have
$$
p_A\le(b_{U\setminus\{j\},i}-w_i)_+ .
$$
In summing these upper bounds replace each triple entry by $(z+w_j)/3$. The total cost is at most $\sum_T R_T+E$, since the sum of the positive deviations from the mean in a triple is at most its range and the mean is reduced by one third of the triple's excess. Thus
$$
\sum_A p_A\le \sum_T R_T+E+
             \sum_{i>j}((z+w_j)/3-w_i)_+ .
$$
The final sum is at most $z+H$. Indeed each term is bounded by $(z-2w_i)_+/3$. At the common mean $\bar w=S_4/4\ge z/4$ their sum would be at most $z$. The increase is bounded by
$$
\frac23\sum_{i=2}^4(i-1)(\bar w-w_i)_+
\le 2(w_4-w_2)\le H .
$$
Now $S_2\ge6z+S_3-\sum_A p_A$ and $S_3=4z+S_4+E$. Substitution yields $S_1\ge17z+3S_4+E-16\ge20z-16=3/2$.

### Contradiction on a selected set of labels

The bounds for bad pairs in the preceding obstruction used only the marking tests and the entry bounds, up to the numerical substitutions. For one bad pair the cost is at most $(2-z)/2=9/16$. For $j\ge2$ such pairs the same summation gives
$$
3\sum_A c_A\le18-25z/2-(1+3z/2)j\le39/16 .
$$
Thus all bad pairs together cost at most $13/16$. A triple with all entries strictly negative must omit a label with $w_i<-z$. At most one label has this property since $S_4\ge z$ and $2-2z<z$. Its cost is at most $(1-z)/3=1/24$.

Sort the six singleton values increasingly. The four smallest have sum at least $3/2$, forcing the third to be at least $1/6$. Take the four largest labels in this ordering. In the test retaining the empty set always mark at a maximum entry. Singletons and the full set have zero negative cost. The sum of the negative parts of the four minima is at most $13/16+1/24=41/48<7/8$, a contradiction. Compactness of the common feasible set gives the strict scale bound. The argument would fail for unrelated singleton data on different four-sets.

### Keeping the unmarked singleton

**Stronger bound.** In fact $\sigma_6>177/314$. Set $z=17/20$. The singleton argument above, up to the substitution of the value of $z$, gives $S_1\ge20z-16=1$ on every four-set. In the global ordering the third singleton is therefore nonnegative and the fourth at least $1/4$. Work on the set of the four largest, so that three singleton entries are at least $1/4$ and none is negative.

As before at most one triple is bad, with cost at most $(1-z)/3=1/20$. Let $j$ be the number of bad pairs and $C$ the sum of their costs $c_A$. Marking the largest entry in each nonempty set in the empty-set test gives
$$
C\ge z-1/20=4/5 .
$$
An individual bad pair costs at most $(2-z)/2=23/40$. If $j\ge3$, the earlier bound for bad pairs gives $3C\le18-25z/2-3(1+3z/2)=11/20$, which is impossible. Thus $j=2$. Both pair losses $p_A$ must vanish. In fact, if $p_A>0$ for $A=U\setminus\{i,j'\}$, the pair test gives
$$
-2c_A\ge B_A>z+w_i+w_{j'}\ge2z-2 .
$$
This would give $C<1-z+23/40<4/5$.

Let $D$ consist of the two complementary pairs $U\setminus A$ of the bad pairs. The formula for $G_A$ gives
$$
\sum_A G_A\ge 2-\tfrac12 S_4+J ,
$$
where
$$
J=\tfrac12\left(\sum_{\{i,l\}\notin D}|w_i-w_l|
                  +S_4-\sum_{\{i,l\}\in D}(w_i+w_l)\right).
$$
Here both sums in $J$ run over unordered pairs in $U$ with the indicated membership. If $D$ is a matching, $J$ is half the variation around the complementary four-cycle, at least the full range. Otherwise let $i$ be the common vertex and $l$ the unused one. Then
$$
J=\operatorname{range}\{w_h:h\ne i\}+(w_l-w_i)_+\ge0 ,
$$
since the complementary edges consist of a triangle and the edge $\{i,l\}$. The sum estimate for pairs now yields
$$
8-2C\ge S_2\ge10z-4+2S_4+J\ge12z-4+J=31/5+J .
$$
Thus $C\le9/10$ and $J\le1/5$.

In the matching case each $w_h\ge z/4-1/5$. In the other case the three entries away from $i$ have average at least $(z-1)/3$ and range at most $1/5$. They are at least $-1/4$, and $w_i\ge-1/4-1/5=-9/20$. Consequently every triple has maximum at least $(z-9/20)/3=2/15$. Each of the four other pairs has sum at least $31/5+2C-6\ge9/5$, and the full set has maximum at least $z/4$.

Again mark at a largest entry in every set. At most two labels receive a mark from a bad pair. Some label with singleton at least $1/4$ receives neither. Every entry marked at that label is at least $1/10$, while all negative contributions together cost at most $C$. The sum of the minima is therefore at least $1/10-9/10=-4/5>-z$, a contradiction. Compactness gives
$$
\sigma_6>\frac12+\frac{10}{157}=\frac{177}{314}.
$$
This argument does not require a consistent choice among tied maxima.

## Reassigning the two negative pairs

**Theorem.** For a six-dimensional cube with one corner deleted,
$$
\frac{53}{94}<\sigma_6\le\frac47 .
$$

We exclude $z=5/6$ in the same marking test. We may choose different marks in different applications of a test. The array, including its six singleton values, stays fixed.

### Locating the negative pairs

The improved singleton sum gives $S_1\ge20z-16=2/3$ on each four-set. Apply this to the four smallest singletons. The third is at least $-1/9$ and the fourth at least $1/6$. Take $U$ to consist of the four largest singletons, distinguishing the smallest of these four as the low label. The other three are high labels.

Call a pair bad if both entries are negative. Write $j$ for their number and $C$ for the sum of their costs $c_A$ as above. The only possible negative triple maximum costs at most $(1-z)/3=1/18$. Indeed two such triples would force $S_4<2-2z<z$. Mark every nonempty set at a largest entry. The empty-set test implies
$$
C\ge z-1/9-1/18=2/3 .
$$
Each bad pair costs at most $7/12$, and three or more would imply
$$
3C\le18-25z/2-3(1+3z/2)=5/6 .
$$
Hence there are exactly two.

### Controlling the losses

Use the two complementary edges $D$, the quantity $J$ and the smaller losses $p_A$ from the preceding argument. Put $P$ equal to the sum of $p_A$ on the two bad pairs only. Keeping those losses in the sum for $G_A$ gives
$$
8-2C\ge S_2\ge12z-4+J-P=6+J-P .
$$
If a bad pair $A$ with complement $\{i,j'\}$ has positive loss, the two corresponding triple entries exceed $w_i,w_{j'}$. The pair test then gives
$$
-2c_A\ge B_A\ge z+w_i+w_{j'}+p_A .
$$
In particular $p_A\le2-2z-2c_A<1/3$, since the other two full-set entries sum to at most two. Both losses cannot be positive, as that would give $C<1/3$. Thus $J\le2-2C+P<1$.

In fact $P=0$. For either edge $\{i,j'\}$ of $D$ and the other two vertices $k,l$ we have
$$
2J\ge w_k+w_l-w_i-w_{j'} .
$$
For a matching this follows from the range bound. For adjacent edges take $i$ common and $l$ unused. The difference $w_k-w_{j'}$ is at most the range away from $i$, and $w_l-w_i$ is bounded by its positive part. A positive loss would therefore imply $2J>3z=5/2$, a contradiction.

### Paying for a change of marks

We now have $J\le2-2C\le2/3$. For a matching the range gives a lower bound $(z-3J)/4$ for each full-set entry. For adjacent edges the other three entries are at most $w_i+J$ for the common vertex $i$, by using the unused vertex as an intermediate value. Hence $w_i\ge(z-3J)/4$. Each entry away from $i$ is at least $(z-1)/3-2J/3$, by the range on those three entries. Consequently every triple maximum is at least
$$
\frac{z+\min((z-3J)/4,(z-1-2J)/3)}3
\ \ge\ \frac19 .
$$
Each good pair has sum at least $6+2C-6=2C$, and the full set has maximum at least $z/4$. There is a high label receiving neither bad mark. Applying the empty-set test again gives $C\ge z-1/9+1/9=5/6$. Hence $J\le1/3$, and the same bound for the triple maxima now exceeds $1/6$. A further application gives
$$
C\ge z-1/9+1/6=8/9,\qquad c_A\ge8/9-7/12=11/36
$$
for each bad pair. All marks outside the bad pairs and the low singleton have value at least $1/6$.

If the two bad pairs meet, mark both at their common label. Since $B_A\ge z-2$, either entry of a bad pair has negative cost at most $2-z-c_A\le31/36$. Only the larger of the two costs at the shared label counts. At least two high labels remain untouched. The sum of the four minima is at least
$$
-31/36-1/9+2/6=-23/36>-z .
$$
If they form a matching, mark the pair containing the low label there and the other at a largest entry. Write $C'$ for the sum of the two selected costs. The low singleton adds no cost because $11/36>1/9$. Adding the two unselected costs to $C'$ gives at least $C'+C$, so
$$
6\le S_2\le 8-C'-C,\qquad C'\le10/9 .
$$
The two untouched high labels give a sum of minima at least $-10/9+2/6=-7/9>-z$. Both alternatives contradict the empty-set test. Compactness and the scale formula give the strict lower bound $1/2+3/47$. The upper bound again follows from the zero array.

## Supporting arguments

The [complete proof file](proof.md) includes definitions, derivations and supporting sections. The [proof index](INDEX.md) identifies each result and the [source list](references.md) records the cited work. See the [reproduction notes](REPRODUCE.md) for verification instructions.
