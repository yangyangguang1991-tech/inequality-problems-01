# Supporting arguments

Section numbers serve as locators within the volume. The following result and its proof appear in the [article](article.md) and [typeset paper](article.pdf).

For a cube missing one corner the optimum in dimension five is 7/12. In dimension six it is strictly greater than 53/94 and at most 4/7. In higher dimensions the squared loss budget divided by the number of free coordinates has a lower bound with both a logarithm and a log-log term.

PC-IP-01-005 · [Article](article.md) · [Index](INDEX.md) · [References](references.md) · [Reproduction](REPRODUCE.md)

The section numbers are stable locators. The subject index groups the material by question. A gap in numbering is intentional.

<a name="s005"></a>

## 5. A class of three-dimensional Hadwiger coverings

<a name="s005-00"></a>

Aiger, Har-Peled, and Žužić’s preprint v3 [R8](references.md#r8) provides eight copies of the convex three-dimensional body and Lean attachments. The last section discusses the seven-copy problem for three-dimensional bodies other than parallelepipeds. Google Research [R9](references.md#r9) describes the involvement of Gemini. We examine the family of all bodies obtained by cutting off only one corner after affine normalization of the cuboid. The scaled copy allows only translation and positive homothety, without rotation.

<a name="s005-01"></a>

### Theorem 4

Let $d\ge2,\ a_i>0,\ W=\sum a_i,\ 0<\varepsilon\le\min a_i$, and set $K=[0,1]^d\cap\{\sum a_ix_i\le W-\varepsilon\}$. The minimum number of strictly smaller copies is $2^d-1$. Taking exactly that number, the minimum common scaling ratio is $\max\{1-\varepsilon/W,\,2/3\}$. When $d\ge3$, the first term takes its maximum value. In three dimensions, this yields a family of cases with exactly seven copies and the optimal scaling ratio arbitrarily close to 1.

<a name="s005-02"></a>

### Lower bound

Each retained binary corner has a coordinate difference of 1 with every other retained corner, and each strictly reduced copy covers at most one corner. If the number equals the lower bound, each copy must cover one retained corner. Thus, in some zero coordinate direction, the upper end of the copy is at most the scaling factor. $K$ includes the diagonal corners $(1-\varepsilon/W)\mathbf 1$, which provides the first lower bound.

<a name="s005-03"></a>

### High-dimensional constructions

Write $\lambda=1-\varepsilon/W$. Use $\lambda K$ for the empty set. For each non-empty proper subset $S$, denote it as $A_S=\sum_{i\in S}a_i$. Use $\lambda K+(\varepsilon\lambda/A_S)\mathbf 1_S$. The maximum of the defining linear form is exactly $W-\varepsilon$. Due to $\varepsilon\le A_S\le W-\varepsilon$, after translation, the starting point of the $S$ coordinates is at most $\lambda$, and the ending point is at least 1. If $x\in K$ contains coordinates greater than $\lambda$, select all such coordinates as $S$. It cannot be the entire set. If all coordinates do not exceed $\lambda$ and the empty set copy is not covered, then $\sum a_ix_i>W\lambda^2$. Arrange the coordinates in a non-increasing order, and reorder the weights accordingly. If the largest coordinate or the two largest coordinates can pass through the corresponding starting points, they are covered by the corresponding copies. Otherwise $a_1x_1<\varepsilon\lambda$ and $x_2<\varepsilon\lambda/(a_1+a_2)$, so the sum is less than $\lambda(\varepsilon+(W-\varepsilon)/2)\le W\lambda^2$. The last step uses $W\ge3\varepsilon$. Contradiction.

<a name="s005-04"></a>

### Plane case

Let $C=W-\varepsilon,\ \lambda=\max(1-\varepsilon/W,2/3),\ H_i=(1-\lambda)C/a_i$. Use $\lambda K$ and its translation $H_i e_i$. There is $H_i\le\lambda,\ H_i+\lambda\ge1$. If a certain coordinate exceeds $\lambda$, another must not exceed its threshold $\lambda$. The corresponding translation covers it. Otherwise, when the empty set copy does not cover, at least one $a_i x_i>\lambda C/2\ge(1-\lambda)C$ is also present within the corresponding translation. The lower bound $2/3$ only needs to be proven at $\varepsilon>W/3$. If $\lambda<2/3$, then three copies must each cover $00,10,01$. The top edge point $(1-\varepsilon/a_1,1)$ can only be covered by a copy that covers $01$. Thus its longitudinal translation is at least $(1-\lambda)C/a_2$ (its transverse translation is non-positive, using a sloping constraint). Similarly, the transverse translation of the copy covering $10$ is at least $(1-\lambda)C/a_1$. Take $\lambda C/2<u<\min((1-\lambda)C,C/2)$. Point $(u/a_1,u/a_2)$ is within $K$, due to $C/2\le\min a_i$. It is neither in the two aforementioned copies, nor in the copy covering $00$ and the sum of slopes up to $\lambda C$. Contradiction. The general three-dimensional seven-copy problem cannot be solved by this theorem. Covering functional background [R10](references.md#r10).

<a name="s011"></a>

## 11. Bodies with several truncated corners

<a name="s011-00"></a>

Following the definition in [Section 5](proof.md#s005), $\Gamma_m(K)$ denotes the minimum scaling ratio of the common homothety for $m$ translations. Exact values are provided for both of the following families, and this does not apply only to shallow cuts. They address the rigidity problem [R28](references.md#r28), a specific subclass arising from the eight-fold theorem in three dimensions.

<a name="s011-01"></a>

### Two opposite corners

Let $0<\varepsilon\le1,\ \delta=\varepsilon/3,\ \lambda=1-\delta$, $K=\{x\in[0,1]^3:\varepsilon\le\sum x_i\le3-\varepsilon\}$. Six retained corners force at least six strictly reduced copies, and $\Gamma_6(K)=\lambda$. The lower bound is derived from the zero-coordinate corner and point owned by each copy $\lambda\mathbf1$. To achieve the lower bound, take $A=3\delta\lambda/2$. Use three $\lambda K+A(e_i+e_j)$ ( $i<j$) and their three reflections at the cube center. The copies of the central reflection are still translation copies, since $K$ is centrally symmetric.

Proof coverage. The coordinates are arranged in a non-increasing order: $x_3\le\lambda,\ x_1\ge\delta$, and $\delta\le A\le1/3$. If $x_2\ge A$, the upper copies of the first two coordinates satisfy all coordinate conditions, and the remaining constraints are $\sum x_i\ge6\delta\lambda$. After reflection, if $x_2\le1-A$, the lower copies only require $\sum x_i\le3-6\delta\lambda$. The two sum intervals overlap. If $x_2<A$, then $\sum x_i<1+2A\le3-6\delta\lambda$, because $\delta\lambda\le2/9$. If $x_2>1-A$ is obtained from reflection on the other side, the conclusion includes the affine octahedron for $\varepsilon=1$.

<a name="s011-02"></a>

### Four corners of one parity

For $v\in\{0,1\}^3$, it is called an odd or even corner depending on the parity of the sum of coordinates. Let $K_\varepsilon=\{x\in[0,1]^3:\|x-v\|_1\ge\varepsilon\ \text{ for each odd corner  }v\}$, where $0<\varepsilon\le1$. Only four strictly reduced copies are required, and $\Gamma_4(K_\varepsilon)=\max\{3/4,\ 1-\varepsilon/[3(2-\varepsilon)]\}$. The two branches meet at $\varepsilon=6/7$. At $\varepsilon=1$ the body is a tetrahedron.

Lower bound. Let the scaling factor be $\lambda<1$. Each of the four copies occupies a distinct even corner. Due to symmetry, start with the copy responsible for the origin, whose translation is $-u$, and each $u_i\ge0$. The point $(1-\varepsilon)e_i$ can only be covered by this copy, as other even corners take the value 1 at some non-$i$ coordinates. The face adjacent to the odd corner $e_i$ is $x_i-x_j-x_k\le1-\varepsilon$, hence $-u_i+u_j+u_k\ge h=(1-\lambda)(1-\varepsilon)$. The sum of two coordinates yields each $u_i\ge h$. Therefore, the maximum coordinate distance for each paired corner is $B=\lambda-h$, and the total distance is at most $C'=\lambda(3-\varepsilon)-3h$. Taking the inner point where the three coordinate distances to an odd corner are all $\varepsilon/3$, it has at least one coordinate distance $1-\varepsilon/3$ to any even corner, hence $B\ge1-\varepsilon/3$. For the center of the solid, $C'\ge3/2$ is also required. These give the lower bounds for the two quantities.

At the origin use $-h\mathbf1+\lambda K_\varepsilon$. Reflect the appropriate coordinates at each of the other even corners. Even parity preserves $K_\varepsilon$, so the resulting sets are translates. The three cutting constraints at the anchor of each copy coincide with those of the original body. It suffices to bound the maximum coordinate distance to the chosen even corner by $B$ and the total distance by $C'$. Select the nearest endpoint for each coordinate. If it is an even corner, the distance for each point is at most $1/2$, and the total is at most $3/2$. If it is an odd corner, denote the three distances in non-decreasing order as $d_1,d_2,d_3$. Their sum is at least $\varepsilon$. By flipping the coordinates of the maximum distance, the three distances for an even corner become $d_1,d_2,1-d_3$, with the maximum being at most $1-\varepsilon/3$, and the total being $1+d_1+d_2-d_3\le3/2$. Therefore, both lower bounds can be achieved simultaneously.

<a name="s011-03"></a>

### Geometric argument

Another method using integer coordinates allows for a direct examination of the four corner constructions. On a uniform grid with 36 nodes per axis, taking a cut depth $1/7,2/7,4/7,6/7,1$, there are 46516, 45776, 40496, 26816, and 15576 lattice points respectively in the original body. By substituting each point into all face constraints of the four candidate copies, the number of unoccupied points is zero in all cases. The conclusion for all real points is given by the previous covering proofs.

<a name="s011-04"></a>

### Relation to the illumination literature

For multiple disjoint cut caps that only use the adjacent edges of the original vertices, qualitative observations indicate that cutting off a vertex does not increase the illumination number: the direction that illuminates the old vertex also illuminates the new vertex created by the cut cap, and the normal outside the cut is a positive combination of the old normal. Therefore, the $2^d-1$ qualitative upper bound for this range can be obtained through a single cut and iteration. Related discussions on cut operations [R29](references.md#r29) and the preliminary work on the near-cube in [Section 5](proof.md#s005) should be retained. No priority claim is made for these formulas.

<a name="s012"></a>

## 12. Exact checks for the alternative Birman weight

<a name="s012-00"></a>

The auxiliary Birman-weight calculation uses exact rational arithmetic on the nested finite differences. In the integer grid $\ell=1,\ldots,6,\ p=2,3,4,7$, the checks cover all 24 choices, including signs, low-order cancellations and the normalized expansion of $\widetilde A_1$ through the tenth term. For example, in $\ell=2,p=3$, the first five terms of the alternative weights are $1,18/5,3007/375,2068/125,32606/1125$, and the gamma-type weights for those parameters give different coefficients. In $p=11/10$, the alternative weights $\widetilde A_2=-16301/52800$ match the values reported in the public certificate. The following equations use BigInt fractions. These finite checks do not serve as infinite-order proofs.

```javascript

function g(a,b){return b?g(b,a%b):a<0n?-a:a}

function Q(a,b=1n){a=BigInt(a);b=BigInt(b);let k=g(a,b)*(b<0n?-1n:1n);return [a/k,b/k]}

const add=(a,b)=>Q(a[0]*b[1]+a[1]*b[0],a[1]*b[1]),mul=(a,b)=>Q(a[0]*b[0],a[1]*b[1]),div=(a,b)=>Q(a[0]*b[1],a[1]*b[0]),neg=a=>[-a[0],a[1]],str=a=>a[1]===1n?String(a[0]):a.join('/');

function bin(n,k){let v=1n;for(let t=1;t<=k;t++)v=v*BigInt(n+1-t)/BigInt(t);return v}

function alt(l,p,K){const r=add(p,Q(-1)),b=div(Q(1),p),s=add(Q(1),neg(b)),N=l+K,M=N+l;

const zero=n=>Array.from({length:n+1},()=>Q(0));

function times(a,b,n){return zero(n).map((_,i)=>{let z=Q(0);for(let k=0;k<=i;k++)z=add(z,mul(a[k]||Q(0),b[i-k]||Q(0)));return z})}

let total=zero(N), C=Q(1);for(let h=0;h<l;h++)C=mul(C,add(s,Q(h)));

for(let j=0;j<=l;j++){let D=zero(M);

for(let k=0;k<=l;k++){let v=j-k,f=[Q(1)];for(let i=1;i<=M;i++)f[i]=mul(f[i-1],mul(Q(v,i),add(s,Q(1-i))));for(let i=1;i<l;i++)f=times(f,[Q(1),Q(v-i)],M);

for(let i=0;i<=M;i++)D[i]=add(D[i],mul(f[i],Q(k%2?-bin(l,k):bin(l,k))))}

if(D.slice(0,l).some(q=>q[0]!==0n)||str(D[l])!==str(C))throw Error('inner');

let f=D.slice(l).map(v=>div(v,C)),g=[Q(1)];

for(let i=1;i<=N;i++){let z=Q(0);for(let k=1;k<=i;k++)z=add(z,mul(add(mul(p,Q(k,i)),Q(-1)),mul(f[k],g[i-k])));g.push(z)}

total=total.map((v,i)=>add(v,mul(g[i],Q(j%2?-bin(l,j):bin(l,j)))))}

for(let i=1;i<l;i++){let d=[Q(1)];for(let k=1;k<=N;k++)d[k]=mul(d[k-1],mul(Q(i,k),add(r,Q(k-1))));total=times(total,d,N)}

if(total.slice(0,l).some(q=>q[0]!==0n)||str(total[l])!==str(C))throw Error('outer');return total.slice(l).map(v=>div(v,C))}

let results=[];let tests=0;for(let l=1;l<=6;l++)for(let p0 of [2,3,4,7]){let p=Q(p0),v=alt(l,p,10);for(let i=0;i<v.length;i++)if(v[i][0]<0n||(l>1&&v[i][0]===0n))throw Error("sign");let a1=mul(Q(l*(l-1),2),add(p,div(Q(1),add(Q(l),neg(div(Q(1),p))))));if(str(a1)!==str(v[1]))throw Error("first coefficient");tests++}

console.log({tests,rellich3:alt(2,Q(3),4).map(str),rellich11over10:alt(2,Q(11,10),3).map(str)});

```

<a name="s012-01"></a>

### Scope of the argument

This auxiliary discussion concerns the results on integer exponents in the Birman-weight problem. For orders two, three, and four, (i) and (ii) cover all real numbers $p>1$. General even orders have clear failure intervals. For the remaining parameters, especially $\ell\ge5$ and non-integer $p$, this paper does not prove that (i) and (ii) hold for all $n$. Only the stated tail estimates are available in that range. For the non-integer case of $\ell=2,\ p\ge p_{**}$, we also do not provide a complete classification for (iii). No priority claim is made here.

[R30](references.md#r30) distinguishes public claims from verified results. The Birman weight question follows the counterexample by TrureTuring. The covering arguments have separate hypotheses. No external formal verification or peer review of these arguments is claimed.

<a name="s013"></a>

## 13. The covering factor for a single missing corner

<a name="s013-01"></a>

### Theorem 9

Let $d\ge3$, $Q=[0,1]^d$, $\mathbf1=(1,\dots,1)$. The compact convex set $K\subset Q$ contains all corners except for $\mathbf1$, and $\mathbf1\notin K$. Denote $\lambda=\max\{t:t\mathbf1\in K\}$. Using $m$ translations of $\mu K$ to cover $K$, the minimum common scaling ratio is denoted as $\Gamma_m(K)$. Then $\Gamma_{2^d-1}(K)=\lambda=1-d_H^{\infty}(K,Q)$ requires $2^d-1$ strictly reduced copies. The Hausdorff distance uses the maximum norm of the coordinates of the chosen cube. The corresponding statement for parallelepipeds follows by an affine change of coordinates.

<a name="s013-02"></a>

### Lower bound and finite evidence

The retained corners have convex hull $H=Q\cap\{\sum x_i\le d-1\}$ because the cutting planes meet the edges of the cube only at original vertices. Thus $(d-1)/d\le\lambda<1$. When $\mu<1$ each translate has width $\mu$ in every coordinate and contains at most one retained corner. With exactly $2^d-1$ copies each contains a retained corner. For some coordinate vanishing at this corner, the upper endpoint of that copy is at most $\mu$. To cover $\lambda\mathbf1$, $\mu\ge\lambda$ is required. This yields $2^d$ witness points, and any set of at most $2^d-1$ points can be covered point by point with arbitrarily small copies.

<a name="s013-03"></a>

### Outer region

Take the support hyperplane of $\lambda\mathbf1$. The components of its outward normal are strictly positive. Otherwise, the linear functional can attain the maximum value over the cube at a retained corner, but the support point $\lambda\mathbf1$ lies inside the cube, which is contradictory. Normalizing the normal to $\sum u_i=1$ gives $u\cdot x\le\lambda$. Let $\delta=1-\lambda,\ t=1-(d-1)\delta$. Substituting into $\mathbf1-e_i$ yields $\delta\le u_i\le t$. Therefore, each $x\in K$ satisfies $\min_i x_i\le\lambda$ and $\sum x_i\le C=d-\delta/t$, and the latter formula comes from $\delta\le\sum u_i(1-x_i)\le t\sum(1-x_i)$.

<a name="s013-04"></a>

### Construction

Write $L=C-(d-1)\lambda,\ b=L/2,\ D=(d-1)(\lambda-b),\ a=\max\{\delta,1-D\}$. Use all proper subsets $S\subsetneq\{1,\ldots,d\}$ for numbering, and take $\lambda H+v_S$. For the empty set put $v_S=0$, for singletons use $v_S=a\mathbf1_S$, and the rest by $v_S=(L/|S|)\mathbf1_S$. From $\delta\le t$, we get $L\ge(d-1)\delta$. Also, $2D-1=(d+1)t+t^{-1}-4\ge2\sqrt{d+1}-4\ge0$. Therefore, $\delta\le a\le1/2\le D$ and $a\le\lambda$, while $2\le k\le d-1$ yields $\delta\le L/k\le b<\lambda$.

Arrange the coordinates in descending order. If $x_2\ge b$, select the first $k=\max\{2,\#\{i:x_i>\lambda\}\}$ indicators. Since $\min x_i\le\lambda$, we have $k\le d-1$. The selected coordinates are at least $L/k$, and the rest do not exceed $\lambda$. The selected coordinates minus the translation still do not exceed $\lambda$, because $L/k\ge\delta$. The sum of coordinates minus $L$ is at most $(d-1)\lambda$. If $x_2<b$ and $x_1\ge a$, select a single-element set. In this case, $\sum x_i\le1+(d-1)b\le(d-1)\lambda+a$. Otherwise, all coordinates do not exceed $\lambda$, and $\sum x_i\le a+(d-1)b\le(d-1)\lambda$. A copy of the empty set is sufficient. Thus, these $\lambda H$ cover the entire outer region. Due to $H\subset K$, the critical scale can be reached.

Finally, $x\mapsto\operatorname{dist}_\infty(x,K)$ is a convex function that reaches its maximum at one of the corners of $Q$. The distance between retained corners is zero, and $\min x_i\le\lambda$ and $\lambda\mathbf1\in K$ give $\operatorname{dist}_\infty(\mathbf1,K)=1-\lambda$. The two-dimensional case cannot be directly generalized. The main diagonal intercept of the triangle $H$ is $1/2$, and the optimal scale for three copies is $2/3$.

<a name="s013-05"></a>

### Preparatory work

Theorem 1 and Note 1 [R31](references.md#r31) of Livshyts–Tikhomirov prove the upper bound on the number of copies when sufficiently close to a cube, and provide an example where only one vertex is replaced, requiring exactly $2^d-1$ copies. Theorem 9 computes the optimal ratio for the entire specified class, without requiring assumptions on proximity, number of surfaces, or smoothness. It provides a precise solution to a class of three-dimensional seven-copy problems discussed in [R28](references.md#r28), Section 4 of the preprint by Aiger, Har-Peled, and Žužić. General three-dimensional bodies other than parallelepipeds remain beyond this proof.

<a name="s020"></a>

## 20. Six cube corners and the nine-vertex problem

<a name="s020-01"></a>

### Theorem 14

Let the three-dimensional compact convex body $K\subset[0,1]^3$ contain exactly six corners. If two missing corners are spatial diagonals or diagonals of the same face, exactly six strictly smaller positive homothets are required. If the two missing corners are adjacent, exactly six are required when their common edge does not intersect with $K$, and seven when they intersect. The boundary can be curved. The illumination number equals the required number of strictly reduced positive homothetic copies, denoted as $c(K)$. All directions are only translated. Rotation of copies is not allowed. The six retained corners give a common lower bound of six.

<a name="s020-02"></a>

### Spatial diagonal

The normalized missing corner is $0,\mathbf1$, then $O=\{x\in[0,1]^3:1\le\sum x_i\le2\}\subset K$. Let $\delta$ be the smaller of the maximum norm distances between $K$ and the two missing corners, $0<\delta\le1/3$. There is $1-\delta\le\Gamma_6(K)\le1-\delta/[4(1+\delta)]$. The lower bound comes from the closest points and the six corners. Each copy must occupy a corner with both zero and one coordinate. To prove the upper bound, take $h=\delta/[4(1+\delta)],\ \rho=1-h,\ B=1/\delta$. Three vectors $t_i$ are at $i$ position $-1$, and the rest are $1+B$. Using translations $ht_i+\rho K$ and $h(\mathbf1-t_i)+\rho K$, there are a total of six.

When $\sum x_i\ge3/2$, take the minimum coordinate $i$. Then $x_i\le1-\delta$, the other two coordinates are at least $1/4$. From $h(1+B)=1/4,\ h\le\delta/2$, it follows that $y=(x-ht_i)/\rho$ lies within the cube. The mixed normal direction reaches its maximum value at a certain retained corner of the cube, so only the two sides of the non-negative normal need to be checked. For $w\ge0,\sum w_i=1$, let $H=\max_K w\cdot x,\ L=\min_K w\cdot x,\ m=\min_i w_i$. The retained corner yields $H\ge1-m,\ L\le m$. There are $H-w\cdot x\ge\max(0,\delta w_i-m)$ and $H-w\cdot t_i\le2w_i-B(1-w_i)\le(2/\delta)(\delta w_i-m)$. On the other hand, $w\cdot x-L\ge\sum(w_j-m)x_j+m(\sum x_j-1)\ge\frac14\sum_{j\ne i}w_j$, and $w\cdot t_i-L\le(1+B)\sum_{j\ne i}w_j$. These two equations give $L\le w\cdot y\le H$, hence $y\in K$. When $\sum x_i\le3/2$ is applied to $\mathbf1-K$ using the upper part argument and then reflected back, the result is still a positive homothetic copy of the original.

<a name="s020-03"></a>

### Adjacent missing corners

Take the two missing corners to be $(1,1,0),(1,1,1)$ and denote their common edge by $E$. The six retained corners imply $T\times[0,1]\subset K$, where $T=\{(x,y)\in[0,1]^2:x+y\le1\}$. First suppose $E\cap K=\varnothing$ and take $\delta=\operatorname{dist}_\infty((1,1),\operatorname{proj}_{xy}K)>0$. Then $1-\delta\le\Gamma_6(K)\le1-\delta/[4(2+\delta)]$. The lower bound is defined by the point closest to the missing edge and a horizontal zero coordinate for each retained corner. For the upper bound, take $h=\delta/[4(2+\delta)],\rho=1-h,B=2/\delta$. The translation vector is $ht$, where the horizontal component of $t$ is one of $(0,0),(-1,1+B),(1+B,-1)$, and the vertical component $s=0$ is either 1.

Take $X=(x,y,z)$, take $z\le1/2$ to get $s=0$, and otherwise take 1. If $x+y\le1/2$, take the horizontal zero vector. The inverse contraction of $(X-ht)/\rho$ is already in $T\times[0,1]$. Otherwise, the smaller horizontal coordinate $i$ does not exceed $1-\delta$, and another $j$ is at least $1/4$. Take $t_i=-1,t_j=1+B$. The inverse contraction still yields a cube. It suffices to check normals whose two horizontal components $p_i,p_j$ are strictly positive. Write the normal as $w=(p_x,p_y,r)$. The cube controls the remaining normals. Set $m=\min(p_i,p_j),\ R=\max(r,0)(1-z)+\max(-r,0)z$ and $H=\max_K w\cdot X$. The inscribed triangular prism gives $H-w\cdot X\ge\max(0,\delta p_i-m+R)$. The circumscribed cube and the vertical orientation give $H-w\cdot t\le2p_i-Bp_j+2R\le(2/\delta)(\delta p_i-m+R)$. Multiplying by $h\le\delta/2$ places the inverse image under the contraction in $K$.

If $E\cap K\ne\varnothing$, a point in the intersection has maximum-norm distance one from each of the six retained corners. Hence at least seven copies are required. We give the matching illumination bound. At points on the top and bottom surfaces as well as $x=0$ or $y=0$, by compactness and the exclusion of both corners, $\alpha>0$ can be uniformly taken, with the smaller horizontal coordinate at most $1-\alpha$. Take six directions: the horizontal ones are $(1,1),(\eta,-1),(-1,\eta)$, and the vertical ones are $\pm1/8$, where $\eta=\alpha/4$ is used. If $x+y<1$ is used, the non-cuboid constraints cannot move. Then $(1,1)$ is used with the vertical direction pointing to the middle layer. If $x+y\ge1$ is used, $+\eta$ is taken in the smaller coordinate $i$, and $-1$ is taken in another coordinate $j$. The normal to any activity’s non-box surface satisfies $p_i(1-X_i)+p_j(1-X_j)+R\le m$, hence $\alpha p_i\le p_j$. If the vertical contribution is harmful, then $|r|\le2m$. Thus, the inner product with the outward normal of each active constraint is strictly negative, and it enters the interior of the box activity surface. The remaining $x,y>0,\ 0<z<1$ points are uniformly directed along the direction $(-1,-1,0)$. This proves that seven is sufficient.

<a name="s020-04"></a>

### The same diagonal

After normalization the missing corners are $(0,0,1),(1,1,1)$. The entire bottom square lies in $K$. Thus $K$ is the region between the bottom square and the graph of an upper semicontinuous concave function $f:[0,1]^2\to[0,1]$. On the opposite diagonal $x+y=1$ we have $f=1$, and $f(0,0),f(1,1)<1$. One can take $0<\alpha<1,g>0$ so that $s=x+y<\alpha$ or $s>2-\alpha$ results in $f\le1-g$. Take four directions $(\pm1,\pm1,\zeta)$, $0<\zeta<2g$, and two directions $(\pm\eta,\mp\eta,-1)$, $0<\eta<\alpha/2$. In the near-origin zone, moving along $(1,1)$ for a parameter length of $(1-s)/2\le1/2$ leads to the anti-diagonal. The concave nature results in an upward slope of the upper interface of at least $2g$, thus corresponding to illumination in the upward direction. The same applies to the other end zone.

In $\alpha\le s\le2-\alpha$, $z>0$, on the constant and line segment, take the parameter length $l\ge\alpha/2$ in the direction $v=(1,-1)$ or $(-1,1)$. For small $t>0$, the base point $P+\eta tv$ is inside the square, and $f(P+\eta tv)\ge(1-\eta t/l) f(P)>z-t$. The selected downward direction is valid. If $z=0$, choose the horizontal diagonal direction entering the base square interior, then slightly upward. As can be seen from connecting the opposite corners and the two base corners $f(P)\ge\min(s,2-s)$, there is sufficient vertical margin. The six directions illuminate all boundaries, and the theorem is proven.

<a name="s020-05"></a>

### Theorem 15 (Seven pairs of antipodal points)

If the three-dimensional convex body $K$ is not a parallelepiped, and its boundary contains seven points that are pairwise opposite to those in $K$, then $c(K)=7$. Here, each pair must be located on two parallel support planes of $K$ respectively. First, use Schürmann–Swanepoel theorem 5.8 [R37](references.md#r37) to perform affine normalization on the seven points, resulting in the product of the three vertices of $T$ and $\{0,1\}$ plus $P=(1,1,s)$, where $0\le s\le1$ is involved. It must also be proven that the entire $K$ lies within this cube. For a pair of support surfaces of $(0,0,0),(0,0,1)$, orient the normal direction such that the former takes the minimum value. The other two endpoints and corresponding vertices force both horizontal components to be zero, hence $0\le z\le1$. For the support pairs of $(0,0,0),(1,0,0)$, the two upper copies force the vertical component to be zero. $(0,1,0)$ and $P$ make the second component both non-negative and non-positive, thus $0\le x\le1$. Swapping coordinates yields $0\le y\le1$. If neither of the two missing endpoints lies at $K$, use the case where adjacent edges contact each other. If one is retained, refer to [Section 13](proof.md#s013). If fully retained, it is a excluded cube. Any reduced copy has a width on the normal direction of a pair of support surfaces that is insufficient to cover both antipodal points simultaneously. Thus, the lower bound is seven.

<a name="s020-06"></a>

### Corollary · Sharp bound for nine vertices

Each three-dimensional convex polyhedron with exactly nine vertices can be covered by seven strictly reduced positive homothety copies. Guo, He, Zhang, and Wu’s Lemma 1–2 and subsequent discussion [R38](references.md#r38) provide an upper bound of eight, and point out the problem of reducing it by one. Draw a diagram where the edge pairs of non-antipodal vertices are connected. If there are two non-intersecting edges, by Lemma 1 of this paper, each pair of endpoints can be illuminated in the same direction. Four points are illuminated in two directions, and the remaining five points are illuminated in one direction each. If all vertices are illuminated, the entire boundary of the convex polyhedron is illuminated, since the active normal directions of points within the faces belong to the set of active normal directions at any vertex of the faces. If there are no intersecting edges, choose any edge, remove its endpoints, and the remaining seven points form pairwise non-facing pairs, as per Theorem 15. It is impossible for all nine points to be non-facing. By the upper bound of Danzer–Grünbaum, at least one edge must exist. If there are fewer than nine vertices, at most seven points require direct point-by-point illumination. At eight points, except for the parallel hexahedron, there must be non-facing pairs. Therefore, the same upper bound covers all three-dimensional polytopes other than parallelepipeds with at most nine vertices.

Seven is the optimal unified bound for this number of vertices. Along the three edges of the vertex, a corner is cut off from the cube with intercept $\varepsilon,\varepsilon,1$, $0<\varepsilon<1$. The convex body retains seven cube corners and only adds two vertices, thus having exactly nine vertices. [Section 13](proof.md#s013) provides $\Gamma_7=1-\varepsilon/(2+\varepsilon)\uparrow1$ when $\varepsilon\downarrow0$. Therefore, the number of copies can be uniformly taken as seven, and there is no unified upper bound on the scaling ratio of seven copies that is less than 1. This still leaves the original problem of whether any three-dimensional body other than a parallelepiped can be covered by seven copies.

<a name="s021"></a>

## 21. Evidence for the nine-vertex case

<a name="s021-00"></a>

The nine-vertex argument uses the geometric lemma of Guo and coauthors and the point-set classification of Schürmann and Swanepoel. Their roles are specified in [the geometric proof](proof.md#s020).

<a name="s021-01"></a>

### Scope of the conclusions

There are separate criteria for signed expansions and expansions with nonnegative coefficients of the second-order alternative weight. For real exponents the individual optimality arguments extend through order seven. A single theorem for all higher orders would need additional assumptions given the negative examples. The geometric cases with six corners, seven relatively antipodal points or nine vertices do not settle the general seven-copy question in dimension three. The collection includes the Gamma weights, integrality and moment questions, information divergences, means, Nesbitt-type bounds, finite free convolution and truncated polytopes. Counterexamples delimit the positive claims. The exact arithmetic checks address finite steps of the proofs.

<a name="s026"></a>

## 26. Cross-polytopal projections and ten vertices

<a name="s026-01"></a>

### Theorem 20

Let $d\ge3$, $O=\{x:\sum|x_i|\le1\}$, $R=\{x:\sum_{j\ne i}|x_j|\le1\ \text{ for each  }i\}$. For each compact convex set satisfying $O\subset K\subset R$, the illumination number is exactly $2d$, and $1/(8d)\le1-\Gamma_{2d}(K)\le1/(d-1)$. Symmetry is not required. This approximation condition is equivalent to the fact that the projection of each coordinate hyperplane onto $K$ is equal to the same projection on $O$. The projection condition is first given by $K\subset R$. In $R$, the sum of the absolute values of any two coordinates is at most 1. Therefore, $\pm e_i$ in the projection can only be projected by these points themselves, leading to $O\subset K$. The reverse is obvious. In fact, $R$ is the convex hull of $\pm e_i$ and all $s/(d-1)$ ( $s\in\{\pm1\}^d$). Let $m=\min|x_i|$ be the symbol point with weight $(d-1)m$, and the remaining axial weights be $|x_i|-m$. The total weight is at most 1.

Take the symbol $\tau_i$ such that $\prod_i\tau_i\ne(-1)^d$, with the subscript cycling. Use $2d$ in the direction $v_{i,\sigma}=-\sigma(e_i+\tau_i e_{i+1}/4)$, $\sigma=\pm1$. At the boundary point $x$, denote $a_i=|x_i|,\ M=\max a_i,\ m=\min a_i$. Because $O\subset K$, $M\ge1/d$, and $x\in R$ yield $\sum a_i\le1+m$. When $m\le M/2$, set the maximum coordinate $i$ to zero, let $t_i=M,\ \sigma=\operatorname{sgn}x_i$, and obtain $\|x+t_i v_{i,\sigma}\|_1\le1+m-3M/4\le1-t_i/4$. If $m>M/2$, then all coordinates are non-zero, and there exists $i$ such that $\operatorname{sgn}x_{i+1}=\tau_i\operatorname{sgn}x_i$. Otherwise, the iterative multiplication leads to a contradiction. At this point, $a_{i+1}>a_i/2$, when the coordinate $i$ is set to zero, the absolute value of the coordinate $i+1$ decreases by $a_i/4$. This results in the same boundary, $t_i=a_i\ge1/(2d)$.

Let $t_0=1/(2d)$. By performing convex interpolation between $x\in K$ and $x+t_i v_{i,\sigma}\in(1-t_i/4)K$, we obtain $x+t_0v_{i,\sigma}\in(1-1/(8d))K$. Shift these $2d$ copies centered at $-t_0v_{i,\sigma}$. All contain the origin, thus covering the entire set with the boundary. On the other hand, in $R$, $\pm e_i$ are pairwise inverse: using coordinate functionals along the same axis, and appropriate $\pm x_i\pm x_j$ for different axes. Therefore, the number of copies cannot be reduced. Projecting a $2d$ copy coverage yields the same number of copies in the remaining $d-1$ dimension, hence $\Gamma_{2d}(K)\ge\Gamma_{2d}(O_{d-1})=(d-2)/(d-1)$. The final formula is given in Lyu–Chen–Wu theorem 2 [R44](references.md#r44). This proves that both sides have the same $1/d$ order. The constants are not claimed to be optimal.

<a name="s026-02"></a>

### Three-dimensional ten-vertex

The nine-vertex conclusion of [Section 20](proof.md#s020) can be extended to all ten-vertex polyhedra in general position. Specifically, if no two sets of three vertices lie on distinct parallel planes, then seven strictly reduced copies are sufficient. Schürmann–Swanepoel Theorem 5.7 [R37](references.md#r37) indicates that each set of six antipodal points must have such a planar arrangement. Therefore, in the antipodal pairing graph $G$, the number of independent pairs is at most 5. If the maximum matching contains at most two edges, the at least six unmatched vertices must be nonadjacent, which is a contradiction. Seven illumination directions are obtained from three nonintersecting pairs and the remaining four single points. This condition, which does not require two sets of parallel three-point pairs, is open and dense in the ten-point coordinate parameter. The conclusion for general positions cannot be extended to all degenerate configurations.

For ten vertices, a matching number of at least 3 or an independence number of at least 7 already yields the upper bound of seven by [Section 20](proof.md#s020). In the remaining case the matching number is 2 and the independence number is 6. By the Tutte–Berge formula there is a vertex set $S$ with $o(G-S)-|S|=10-2\cdot2=6$, where $o$ counts the odd components. By selecting a point in each component, an independent set is obtained, hence $S=\varnothing$. There can be at most six odd-order complete graph components. If there are non-complete components, one more non-adjacent vertex can be added. Even-order components will also receive an additional vertex. Thus, only $K_5$ with five isolated vertices remains, or two $K_3$ with four isolated vertices. It has not yet been proven that neither of these graphs is impossible, nor has the problem of any ten-vertex polyhedron been solved.

<a name="s027"></a>

## 27. Sources for projection and truncation arguments

<a name="s027-01"></a>

### High even-order finite examples

Take $p=3/2,\ s=1/3$. Directly apply the original finite difference approximation without using asymptotic formulas. Let $z=\ell+w$. The values of $B_\ell(z;1/3)$ at each pair of endpoints are strictly negative and positive respectively. Arranged according to $\ell=2,4,10,20,48,100,200$, the brackets of $10^5w$ are sequentially $(1317,1318),(1518,1519),(1965,1966),(2410,2411),(3064,3065),(3666,3667),(4262,4263)$. For each rational node, use integer cube roots to enclose the real cube roots, and then put all terms of the finite difference over a common denominator. The finite checks certify existence within these intervals. No claim of uniqueness follows from the sign tests alone.

<a name="s027-02"></a>

### Original problem and prior results

The preprint by Joós [R46](references.md#r46) and the published article [R47](references.md#r47) both state Conjectures 2 and 3. Care is needed to match dimension and number of copies. See also the finite-witness argument [R48](references.md#r48) and the low-dimensional computations of Lyu, Chen and Wu [R44](references.md#r44). The fact that a cubic diagram cannot be exactly three-colored is Payan’s existing theorem. We have not found any prior proof applying this reasoning over the entire $d\ge6$ range. Limited searches do not prove originality. The three-dimensional ten-vertex results are limited to the configurations and sufficient conditions given in [Section 26](proof.md#s026).

<a name="s027-03"></a>

### Recent research records

Andriy Prymak's preprint [R49](references.md#r49) obtains an upper bound of 32 illumination directions for centrally symmetric convex bodies in dimension four by using an inscribed cross-polytope and a circumscribed parallelotope. [Section 26](proof.md#s026) determines the exact illumination number in a projection-restricted class. This does not improve the general four-dimensional bound. See also Sun and Vritsiou [R50](references.md#r50) for other symmetry conditions. The three-dimensional preprint by Google [R34](references.md#r34), the original research record by OpenAI [R18](references.md#r18), the theoretical physics report by Anthropic [R19](references.md#r19), and the Left to Solve status page [R30](references.md#r30) distinguished author reports, formal verification, and claims yet to be independently verified in the preceding text. [Section 21](proof.md#s021) retains the manuscript of the convex curve which discloses the participation of Claude, ChatGPT, and Gemini. 

<a name="s027-04"></a>

### Scope of the argument

For the discrete Birman process [R26](references.md#r26), it is conjectured that the full real parameter range of equations 5.6(i) and (ii) includes orders 1 to 7. General cases for order 8 and above have not yet been proved. For (iii), the second-order classification is invariant in section 18. It is now known that each $1<p<2$ fails for all sufficiently large even orders, while each fixed order holds for all sufficiently large real exponents. Whether $p\ge2$ holds for all orders, and the exact classification of the three-dimensional real parameter axis, remains unresolved. The cross-polytope conjecture 2 has been analytically proven, while the high-dimensional exact values for conjecture 3 are unknown, as is the seven-fold problem for general three-dimensional bodies other than parallelepipeds in three dimensions. All previous chapters, counter-examples, and executable proofs are retained.

<a name="s037"></a>

## 37. Three-dimensional polytopes with exactly ten vertices

<a name="s037-01"></a>

### Theorem 27

Each three-dimensional convex polyhedron with exactly ten vertices $P$ can be covered by seven strictly smaller positive homothets. Seven is the optimal unified constant for this number of vertices. The lower bound can be achieved by cutting off a small corner from a cube, leaving seven cube corners and adding three new vertices, while the remaining seven corners remain antipodal to each other. The upper bound is proved below, allowing all degenerate support configurations.

Use $B=P-P$ as the norm unit ball. The distance on $P$ is at most 1. Two points have a distance of 1 only when they are opposite to each other with respect to $P$, that is, a pair of parallel support surfaces can pass through each other. Vertex pairs that are not opposite can be illuminated in the same direction, and illuminating all vertices results in a well-lit polyhedron. [Sections 20](proof.md#s020) and 26 have already dealt with cases where the non-opposite graph contains three non-intersecting edges and a set of seven points. There are only two other graphs: $K_5$ with five isolated points, or two $K_3$ with four isolated points. Let the set of isolated points be $U$. The distances within the clique are strictly less than 1, and the distances between any two other points are 1.

<a name="s037-02"></a>

### Lemma · Two Geometric Lemmas

First, the classification of three-dimensional six-point equidistant sets by Schürmann–Swanepoel theorem 3 [R63](references.md#r63) offers two options. The six points are the six vertices of an affine octahedron, or they are divided into non-degenerate triangles $T,T'$, and their differences $T-T'$ lie on the same support surface of the norm unit ball (the equidistance scale is normalized). The support functional of the latter contains $T$ and $T'$ in the two extreme value layers of $P$, due to $B=P-P$. Second, in any norm plane, a pair of points with a distance of 1 is represented as $0,u=(1,0)$. The unit disk is an even concave function for horizontal chord lengths at height $h$, with a central chord length of 2. If $h>0$ is below the upper support line and $\|z\|=\|z-u\|=1$ and $z,z-u$ are the endpoints of the chord, with a chord length of 1. The concavity ensures that there is at most one internal height that reaches this value. When the top support chord length is at least 1, the positive half-solution exists only on the top line and forms a segment parallel to $u$, allowing it to reduce to a point. The negative half-solution is given by $z\mapsto u-z$, and there is no solution on the line connecting the two anchor points. If the solution $x,y$ lies on the opposite side, then $(x+u-y)/2$ lies on the same side of the solution segment, hence $2\le1+\|x-y\|$. In conclusion, there can be at most two polars in the plane that are 1 units away from both anchor points and less than 1 unit apart from each other. When there are two such polars, their line segments are parallel to the line segments connecting the anchor points.

<a name="s037-03"></a>

### Five-point group, five isolated points without four points coplanar

$U$ The unique affine dependent coefficients have no zero terms. It is impossible for one side to have only one point (each point being a pole), hence the positive and negative assignments are written as $(p,q;-a,-b,-c)$, $p+q=a+b+c=1$. Each negative coefficient is at most $\min(p,q)$. For example, the support functionals at $p$ and $a$ are normalized to 1 and 0, while the remaining values belong to $[0,1]$. Substituting these into the affine dependence yields $p\le1-a$. The same comparison is then applied to $q$. For each vertex $x$, $U+x$ cannot be an affine octahedron, because removing any vertex of the octahedron leaves a parallelogram. Thus, there are two sets of three-parallel support layers. In the layer where $x$ is located, the sum of the dependency coefficients of the two isolated points is zero. The other three isolated points uniquely determine the opposite plane (and uniquely determine the parallel plane in which this pair lies). Each pair can accommodate at most two cluster points. Five cluster points require at least three pairs of equal but opposite values. If $p=q=1/2$, at most one negative coefficient can equal $1/2$, and at most two pairs. If $p<q$, all negative coefficients are at most $p$, then all three must be equal to $p$. After swapping the positive point numbers, only $p=1/3,q=2/3,\ a=b=c=1/3$ remains.

Taking point $p$ as the origin and three negative points as $e_1,e_2,e_3$, then point $q$ is $(1/2,1/2,1/2)$. The cluster point at the same level as $0,e_i$ falls at $x_j+x_k=0$, while the opposite layer is defined by three additional isolated points as $x_j+x_k=1$. All three are used, so these three coordinates are combined to form new coordinates, yielding $P\subset[0,1]^3$ and $U=\{000,011,101,110,111\}$. Every cluster point lies on at least one of the three coordinate planes. If the first zero plane contains two points $x,x'$, the second lemma gives $x'-x=t(0,1,1),t>0$. Take a non-zero linear functional $n$ that minimizes $000$ and maximizes $x$. Comparison with $011$ and $x'$ gives $n_2+n_3\ge0$ and $\le0$, respectively. The two coefficients cannot both vanish, since the functional would then be constant on the zero face containing both extrema. After exchange and transformation, $n_2=1,n_3=-1$ can be obtained by combining the two coordinates and scaling. Comparing $101$ yields $n_1\ge1$. Then $n(110)\ge2$, and $n(x)=x_2-x_3\le1$ can also be obtained. This is contradictory. Cycling the coordinates shows that each of the three faces contains at most one cluster point. This excludes a group of five.

<a name="s037-04"></a>

### Five-point group, four isolated points in one plane

The four coplanar antipodal points form a parallelogram (the equal case for four antipodal points in a plane). Normalized to $(\pm1,\pm1,0)$, the fifth point is $p=(0,0,1)$. The unique octahedral supplement point is $o=(0,0,-1)$. For the remaining vertices, when arranged in three-by-three layers, the two isolated points at the same layer must be the endpoints of the base, because the unique affine dependence of the five points occurs in alternating positive and negative values at the four corners, which is zero at $p$. This layer is $\pm x-z=1$ or $\pm y-z=1$, and the corresponding function on $P$ lies within $[-1,1]$. $o$ exists on all four outer layers, thus it can be assigned to any enabled layer. Each layer can accommodate at most two cluster points. If the two layers $F_\pm:\ \pm y-z=1$ are enabled simultaneously, their union can also accommodate at most two. If $F_+$ contains two points (replacing the numbers as needed), the two points $v,v'$ are arranged in increasing order of the first coordinate. By the plane lemma, the remaining coordinates are identical, and this is denoted as $(1-t,-t)$. The support interval of the other layer gives $0\le t\le1$. Choose $n$ such that $b=(-1,1,0)$ is minimal and $v$ is maximal. Comparing $(1,1,0)$ and $v'$ yields $n_1=0$. Then comparing the other two corners with $p$ gives $n_2=-A\le0,\ n_3\ge-A$. From $v$, the maximum is $2A\le t(A-n_3)\le2At$. $A=0$ will give $n(v)\le n(b)$, which contradicts the strict separation of the two supporting planes, hence $A>0,t=1$. Thus, these two points are also in $F_-$, filling up that layer. The same applies in the $x$ direction. With three active layers, one opposite pair contains at most two points in total and the third layer contains at most two more. Four layers split into two opposite pairs. With one or two layers the individual bounds suffice. All cases exclude a group of five.

<a name="s037-05"></a>

### Two three-point groups, four isolated points in the same plane

Let $U=(\pm1,\pm1,0)$, and assume the two blocks are $X,Y$. The support functional between the two ends of the same base edge has a cross-section perpendicular to that edge. Thus, there are two non-empty feasible parameter intervals, which respectively make $|x+kz|\le1$ and $|y+lz|\le1$ valid for all $P$. By taking the relative internal parameters of these intervals and performing shear, the selected $k,l$ becomes zero. Therefore, the cross-section of $P$ in the base plane is square, and both the square and the vertices satisfy $z\ne0$. If the three points within a solid have $z$ same sign, each axis touches at most one side (the solid cannot contact the opposite support surface). Select a small horizontal vector pointing inward toward each touched side, and take its vertical component $-\mathrm{sgn}(z)$, so that all three rays intersect the square interior and the base plane. The open segment from the original vertex to this interior point lies within $P$, which is the interior of the small disk of the base plane near that point and the three-dimensional cone generated by the vertex. Thus, the solid can share a common direction. The other clique contributes a pair and a singleton. Assigning one direction to each of the four isolated vertices gives seven directions in total.

If both cliques contain positive and negative heights, each point has a point of the same sign in the opposite clique. A pair of the same sign from different cliques together with $U$ cannot form an octahedron, because the two extra points would have to be negatives of each other. Hence there are two layers of three. If either contained three base vertices it would contain the whole base, leaving only two points. Thus each contains two base vertices and one exterior point. The two distinct parallel base edges must be opposite. The layer equations are $x+kz=\pm1$ or $y+lz=\pm1$. Since the two external points have the same sign and touch the opposite ends respectively, any increase or decrease in the parameters will violate one of the constraints. Therefore, the feasible parameter for this axis is a single point. Each cluster then touches such a side. The same cluster touches only one side per axis, and the two points on the same side are 1 unit apart from the two base corners of that side. The plane lemma forces them to be at equal heights. Thus, the positive and negative parts of each cluster occupy distinct axes. Both axes have unique values for their parameters. Points with the same sign across clusters touch the opposite side on one axis, and points with different signs do the same on the other axis. The cross-group opposite charge points $x_+,y_-$ therefore cannot be paired with parallel layers along any axis. If it forms an octahedron, then $y_-=-x_+$ will be on the same side as $y_+$ with opposite charges, which is also contradictory. This exhausts all coplanar cases.

<a name="s037-06"></a>

### Two three-point groups, four isolated points are affinely independent

Using barycentric coordinates of the four vertices, $U$ is written as $e_1,\ldots,e_4$ ( $\sum\lambda_i=1$). Each cross group corresponds to $x,y$ and $U$ in a six-point equidistant set. If arranged in a three-by-three pattern, the number of isolated points in each layer is 3 and 1, or 2 and 2. The former gives $A_i:0\le\lambda_i\le1$ and $x,y,e_i$ at the high end. The latter gives $B_{ij}:0\le\lambda_i+\lambda_j\le1$, with two points located at both ends. It suffices to use $B_{12},B_{13},B_{14}$. The other three strips are their complements in the index set and give identical bounds. If it is an octahedron, the four affine independent original vertices contain exactly a pair of opposite vertices, and the other two must be $e_i+e_j-e_k,\ e_i+e_j-e_l$, where the four indices are distinct. Choose one witness for each of the nine cross pairs. Let $S$ be the set of strip types $A,B$ used by the witnesses. Their closed strips intersect in the container $C_S$. The seven possible types give $2^7=128$ subsets to check.

Each vertex records the low and high endpoints it encounters in various intervals, and indicates whether it is a specific octahedral complement point. A support type can witness at most two other vertices for a fixed vertex. In $A_i$, the high surface can use $e_i$ as an anchor point with that fixed vertex. In $B$, the end surface can use two isolated points on the same side as an anchor point. There can be at most one octahedral partner. Consequently each point needs at least two available types, counting a possible octahedral pairing as one. Each active strip must have at least one and at most two incident points in each group at the relevant endpoints. A group cannot meet both endpoints of a single strip. At the upper endpoint of $A_i$ the two groups cannot both have two points. Otherwise, the line connecting the two $Y$ points must be parallel to the two lines from $e_i$ to the two $X$ points, forcing three distinct extreme points to be collinear. For $B$, both groups must use the opposite endpoints. Each edge of the container holds at most two extreme points of the configuration, including any points of $U$ on the edge. Each zero-dimensional face holds at most one. The same special complement points cannot be repeated. Check each of the nine cross pairs for a common upper endpoint of type $A$, opposite endpoints of type $B$, or an octahedral pairing. These deletion conditions eliminate only geometrically impossible configurations. The remaining candidates are handled separately in the following section.

The algorithm in Appendix F lists the various relative faces $C_S$. It intersects $[-20,20]^3$ without missing any faces. By taking the rank $r$ of the movable normal matrix and setting the other coordinates to zero, all function values can still be represented. This full-rank cross-section is bounded and contains representatives of all original faces. The absolute value of the integer Cramer determinant at its vertices is at most $r!\le6$, with a non-zero integer denominator, and the right-hand side is given by $\{-1,0,1\}$. Thus, the representatives within the cross-section can be obtained strictly inside the box, and the perturbation can also restore the original surface relative dimension. Enumerate the three-plane intersection points between the box and the interval boundaries, calculate the markers, and then use convex combinations to verify the accurate markers on the relative open surfaces. The absolute value of the actual non-zero third-order determinant is only 1 or 2, and the program performs individual checks. The mask is encoded in order from low to high $A_1,\ldots,A_4,B_{12},B_{13},B_{14}$. The surviving (mask, configuration number) is $(54,1),(57,1),(85,1),(90,1),(99,1),(108,1),(112,4)$. The first six differ only by tetrahedron coordinate permutations.

Mask 112 uses only three $B$ symbols. Using three binary sums as coordinates, $U$ corresponds to the four cube corners with the same parity. The octahedron supplement points are excluded because certain binary sums do not belong to $[0,1]$. Each face contains at most one element of the same group. Indeed, this face can be transformed into a zero face containing $000,011$, with the other two corners being $101,110$. The above shows that $000$ as the smallest functional and three comparisons lead to the same contradiction, without the need for $111$. Three $B$ can at most witness three pairs, and cannot cover nine pairs. For mask 54, the other two corners of the container are $T=(0,1,1,-1),\ T'=(-1,1,1,0)$. The output markers (low-end mask, high-end mask) are a group $(0,18),(0,36),(0,48)$, and another group $(16,4),(32,2),(48,0)$. By substituting the four used intervals, the former has one point in the relative interior of each of $[T,e_1],[T,e_2],[T,e_3]$, and the latter has one point in the relative interior of each of $[T',e_2],[T',e_3],[T',e_4]$. Take $q=(1/4,1/4,1/4,1/4)$. For $x=\alpha T+(1-\alpha)e_j,\ 0<\alpha<1$, there is $x+\alpha(q-T)=\alpha q+(1-\alpha)e_j\in\mathrm{int}(\mathrm{conv}\,U)$. Thus $q-T$ illuminates the first group and $q-T'$ the second. With one direction for each of the four isolated points, six directions suffice in this case. Across all cases the upper bound is seven.

<a name="s042"></a>

## 42. Parity, cube corners and illumination

<a name="s042-01"></a>

### Theorem 31

Let $d\ge3$, $Q=[0,1]^d$, and $H$ be the convex hull of all odd-parity corners (with an odd sum of coordinates). If $H\subset K\subsetneq Q$ is a convex set, then $I(K)\le2^d-1$ holds, and the constant is sharp. In three-dimensional cases, by retaining only the four interlaced corners of the cube, an upper bound of seven directions is obtained, which holds for any boundary. When one even corner is removed and all remaining corners are retained, the lower bound is given by $2^d-1$ pairs of opposite-cornered corners.

<a name="s042-02"></a>

### Hat with a cap

More generally, let $D$ be the set of missing corners, which is independent in the hypercube graph. All other corners remain intact. Let $R=\mathrm{conv}(V(Q)\setminus D)$, $L_c(x)=\|x-c\|_1$, then $R=Q\cap\bigcap_{c\in D}\{L_c\ge1\}$. It suffices to verify that the latter has no additional vertices. At the relative interior of a minimal cube face, with dimension $k\ge1$, the corresponding $c$ for the active face must be identical to the fixed coordinates of that face. If two sections move, according to $2\le\|c-c'\|_1\le L_c+L_{c'}=2$, all non-integer coordinates can only occur in the two distinct positions. At $k=2$, the two diagonal motion equations coincide. At $k\ge3$, at most one section moves. At $k=1$, there are no moving sections inside the open edges. None of these points are new vertices.

Select $J\subset D$. If the degree of adjacency of each retained corner is at most $d-2$ with $J$, then $I(K)\le2^d-|J|$. Each retained corner receives a direction into the cube, with amplitude $\varepsilon>0$ for the axis pointing to the adjacent corner of $J$, and 1 for the rest. It enters $\mathrm{int}\,R$, because the cross-sections active at the retained corners all originate from adjacent corners. On each such cross-section, the derivative is at least the sum of all amplitudes minus twice the maximum amplitude, and this quantity is strictly positive (at least two 1s, $d\ge3$). The convex combination of retaining corners is also illuminated by the direction of at least one positive-coefficient corner. Each of $D\setminus J$ is assigned an inward direction with a full amplitude of 1. Set $c\in J$ to 0, if $\sum x_i<1$. Take $i$ to make $x_i=\max x_j$. Use the lamp of the adjacent corner $e_i$. Relative to $c$, in this direction, only the $i$ axis is $-\varepsilon$, and the remaining components are positive. The coordinates and increase rate are at least $1-\varepsilon$. Uniformly take $\varepsilon/(1-\varepsilon)<\min_{c\in J,x\in K}\|x-c\|_\infty$ (no such condition is required for $J$ when there is no time). When the ray passes through $\sum y_j=1$, all coordinates are strictly positive and strictly less than 1. For any other missing corner $c'$, the support size of 1 for $A$ is at least 2, and $L_{c'}(y)=|A|+1-2\sum_{j\in A}y_j>1$, since there are positive coordinates beyond the binary $A$. Thus, moving a little further leads to entering $\mathrm{int}\,R$. For $D\setminus J$, the angular cap is treated similarly, using the fully positive direction. The theorem is obtained by taking $J$ as a missing even corner.

<a name="s042-03"></a>

### Retaining exactly the odd corners

Write $N=2^{d-1}$. Currently, all even corners are missing. Let $q=2^{\lfloor\log_2d\rfloor}$, traverse $\mathbb F_2^{\log_2q}$ with $d$ column vectors and repeat as needed. Divide the even corners into $q$ equal categories based on the composite value $\sum c_i v_i$ (after preserving the verification coordinates, the mapping has full rank, as there are 0s and a basis in the columns). Take two of these categories for independent illumination of the even corners, and use the rest for $J$. Each odd vertex’s adjacent vertex contains every combination, hence $I(K)\le N+2N/q$. If each edge contains a segment of positive length $K$ starting from its own retained vertex, and more strongly $I(K)\le N+K(d-1,1)$, where $K(n,1)$ denotes the minimum number of codewords for a binary code of radius 1 covering the Hamming space. Indeed, selecting an even vertex set to cover all adjacent odd vertices (excluding the parity bit is such a code). Each odd corner has a magnitude of 1 directed toward the selected adjacent even corner, while the others have a magnitude of $\varepsilon$. This represents a positive combination of the inward direction on that axis and the full magnitude diagonal direction. The positive edge segments can extend up to $\mathrm{int}\,K$. Each ray of an unselected even corner at most points at a coordinate of magnitude $\varepsilon$, while another coordinate has a magnitude of 1, still using the above corner cap argument.

<a name="s042-04"></a>

### Complete calculation of cutting a plane at each corner

For all even corners, a positive-weight hyperplane cuts along the corner. The cutting points of each relevant edge lie strictly within that edge. In the locally inward coordinates with $c$ as the origin, the conditions for the sides are $\sum_jw_{c,j}|x_j-c_j|\ge h_c$, $w_{c,j}>0$, and $0<h_c<\min_jw_{c,j}$. The slices do not intersect with each other, as the cut-off regions all lie within the corner cap of $L_c<1$. For the odd corner $a$, set it to $c_i=a\mathbin{\oplus}e_i$ (flip the $i$ th bit), define the matrix $M^{(a)}_{ii}=0,\ M^{(a)}_{ij}=w_{c_i,j}/w_{c_i,i}\ (i\ne j)$, and let $B=\{a:\rho(M^{(a)})\le1\}$. Then

$$
I(P)=N+|B|.
$$

Each odd corner requires a light from its own open orthant, thus $N$ lights are needed in total. When illuminating the new vertex on the $i$ th edge of $c_i$, all other coordinates must be strictly inside. All illumination directions can be perturbed slightly to maintain illumination on all finite vertices, so directions with zero coordinates can be excluded. Only the orthants of $a$ or $c_i$ are available. Use a lamp located in the $a$ quadrant with coordinates of $v_j>0$, to illuminate all these $d$ new vertices, which requires exactly $M^{(a)}v>v$. This is equivalent to $\rho(M^{(a)})>1$ by Perron–Frobenius.

Two bad corners cannot have Hamming distance two. If $b=a\mathbin{\oplus}e_i\mathbin{\oplus}e_j$, the products of the two off-diagonal entries in their respective principal blocks at $i,j$ are reciprocals. $d\ge3$, and all off-diagonal entries are positive. The spectral radius of the two-by-two principal submatrix is strictly less than that of the entire matrix. Therefore the two corners cannot both be bad. The closed radius-one neighborhoods of the bad corners are thus disjoint, and each bad corner must have a light in the second quadrant or a light in an adjacent even-corner quadrant. The disjointness provides a lower bound. The upper bound uses the positive Perron vector for good corners. For bad corners, two lamps are used: the first lamp has a span of 1 and the rest is minimal, covering $d-1$ types of cut edges outside that axis. The second lamp has a minimal span for that axis and 1 for the rest, completing the remainder.

<a name="s042-05"></a>

### Sharp construction

Given any odd corner code $B_0$, where the distinct corner distances are at least 4. For each $a\in B_0$, its adjacent corner $c_i$ is assigned $w_{c_i,i}=M>d-1$, and the rest are 1. All unassigned weights at even corners are one, and a sufficiently small positive intercept is adopted uniformly. In this case, each $a\in B_0$ is a bad corner. An unselected odd corner with a neighbor assigned to a selected odd corner has Hamming distance two from that selected corner. By the property of bad-corner distances, they must be good corners. If no such adjacent corner exists, the matrix consists entirely of unit non-diagonal weights, and the spectral radius is $d-1>1$. Thus, the set of bad corners is precisely $B_0$. Deleting a parity coordinate gives a code of length $d-1$ and minimum distance at least three. Conversely a parity extension restores distance at least four. Therefore, the largest illumination number in this truncated family is exactly $N+A(d-1,3)$. Put $r=\lceil\log_2d\rceil$ and assign distinct binary columns of length $r$ to the coordinates. Some syndrome class contains at least $N/2^r$ odd corners, and the minimum distance is at least four. This yields the maximum illumination number over convex bodies retaining exactly the odd corners, which is $N+\Theta(N/d)$. When $d=2^m\ge4$, the perfect Hamming code corresponds to $A(d-1,3)=K(d-1,1)=N/d$. Under the condition of regular edges, even if the boundary can be curved, the maximum illumination number is exactly $N+N/d$.