> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/STRIP.md) · source SHA-256 `98ea7b080643d38d89d392133489f679c897008416db558169786e5aa59ad627`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Rigidity in a strip with a unit boundary

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

The argument here is geometric. It uses neither global optimality nor a bound on the smallest positive gap. It supplies the row structure needed in [LAYERS.md](LAYERS.md).

## Claim

Fix a positive integer $`m`$ and write $`a=\sqrt3/2`$. Consider convex polygons $`K`$ with $`k\to\infty`$ unit sides, vertices $`p_i`$ in positive order, maximum turn tending to zero, and, after centring, $`D^{-1}K`$ converging to the closed disk of radius $`1/2`$ for $`D=\operatorname{diam} K`$. Include all vertices in a unit-separated set in $`K`$. Write $`S`$ for the vertices and any selection of other points of this set of depth at most $`ma+o(1)`$, with the upper error uniform. Put $`N=|S|`$.

For all sufficiently large members,
```math
 N\le (m+1)k .
```
If equality holds, $`S`$ consists of all $`m+1`$ rows to uniform error $`o(1)`$. More precisely, with $`e_i=p_{i+1}-p_i`$ and $`n_i`$ the inward unit normal to that side, its points can be indexed by
```math
 x_{j,i}=p_i+(j/2)e_i+ja n_i+o(1),\qquad
 0\le j\le m,\quad i\pmod k,\qquad x_{0,i}=p_i. \tag{1}
```
If $`r=(m+1)k-N\ge0`$, for any fixed small accuracy $`\tau>0`$ all but $`O_{m,\tau}(r)`$ indices have the indicated row structure to accuracy $`\tau`$ on a fixed neighbourhood. The neighbourhood can have any fixed finite size, with the constant allowed to depend on it. Structure here includes absence of any additional points of $`S`$ between the indicated rows. No assertion about points in the original set omitted from $`S`$ is needed.

## Local area bound at a straight edge

Start in the Euclidean strip $`0\le y\le ma`$ with an arbitrary locally finite set of unit-separated points. Enlarge the strip by $`a/2`$ at both edges. At each point take its closed Voronoi cell intersected with the enlarged strip and its closed disk of radius $`4/5`$. I claim that the resulting cell has area at least $`a`$. Equality forces six unit neighbours at consecutive angles of $`\pi/3`$ at an interior point. At a point of a boundary line equality forces two horizontal unit neighbours and the two unit neighbours at angles $`\pi/3,2\pi/3`$ to the horizontal, measured toward the strip.

First, in the absence of the strip cut, consider any half-disk of radius $`R=1/\sqrt3`$ with centre the given point. On a circle of radius $`\rho\in(1/2,R)`$ the portion outside the Voronoi cell consists of arcs of half-width
```math
 \alpha_i=\arccos(s_i/(2\rho)),\qquad
 1\le s_i\le2\rho,\qquad
 \alpha_i\le\alpha=\arccos(1/(2\rho)).
```
Here $`s_i`$ is a neighbour distance. There is a gap of at least $`\pi/3-2\alpha`$ between any two consecutive arcs. To see this, at $`\rho=R`$ the corresponding open arcs cannot overlap. Otherwise three separated points are in a closed radius-$`R`$ disk with at least one strictly inside. This is impossible since two of their directions from the centre make angle at most $`2\pi/3`$, giving distance at most one, and equality for all three requires equal lengths $`R`$ and angles $`2\pi/3`$. The case of a point at the centre is immediate. On decreasing $`\rho`$, each $`\alpha_i`$ shrinks at least as fast as $`\alpha`$, by the derivative $`s_i/(\rho\sqrt{4\rho^2-s_i^2})`$. This proves the gap bound.

On an interval of angular length $`\pi`$, at most $`6\alpha`$ is covered by the arcs. For at most three intersecting arcs use their lengths. For at least four use the three intervening gaps. This gives the same lower bound on the area in the half-disk as for the regular hexagonal Voronoi cell of the unit triangular lattice, namely $`a/2`$. Indeed in that example the angular coverage is exactly $`6\alpha`$ on every semicircle. If no strip cut affects the radius-$`R`$ disk, the two halves give the claim. Equality requires six neighbours of length one by considering radii arbitrarily close to $`1/2`$. A locally finite set has only finitely many neighbours to consider. Separation now forces the six equally spaced directions.

Otherwise let $`t<R-a/2`$ be the distance of the point from the nearer original boundary line and use coordinates at the point with the positive vertical axis going into the strip. The other boundary cut cannot affect the inward half-disk. In the outward half-plane the cell contains
```math
 (x,-h),\qquad 0\le h\le H=a/2+t,\qquad |x|\le 1/2-th .
```
Indeed a neighbour vector $`v`$ has vertical component at least $`-t`$, so
$`v\cdot(x,-h)\le |v||x|+th\le |v|^2/2`$. The displayed region lies in the radius-$`4/5`$ disk since $`1/4+R^2<16/25`$. Its area is $`H-tH^2\ge a/2+2t/3`$. Equality in the cell bound requires $`t=0`$. Both horizontal unit neighbours must then occur, since otherwise on the corresponding side a neighbourhood of $`(\pm1/2,0)`$ would be strictly in the Voronoi region and would provide extra outward area. With those two neighbours, equality in the inward half-disk for radii near $`1/2`$ requires two more inward unit neighbours. Separation forces the stated angles. This proves all the claims about equality.

## Curved coordinates and the bounded correction at a cut

For real $`s=i+\lambda`$ with $`i\in\mathbb Z/k\mathbb Z`$ and $`0\le\lambda\le1`$, interpolate the inward unit bisectors $`u_i`$ and the vertices by
```math
 F(s,t)=p_i+\lambda e_i+t((1-\lambda)u_i+\lambda u_{i+1}).
```
On each strip of bounded $`|t|`$ these are coordinates for large members. Here are the details. Points on the boundary a bounded distance apart have bounded short arclength separation, by near radiality of the supporting normals and the inscribed disk of radius $`(1/2-o(1))D`$. In fact the polar angle along each side increases at rate $`(2+o(1))/D`$. Thus any two parameters with the same image have bounded cyclic separation. On bounded windows the piecewise derivative of $`F`$ differs uniformly by $`o(1)`$ from a fixed rotation. Integrating along a segment of parameters gives injectivity there, hence everywhere on the indicated cylinder. It also gives Jacobian $`1+o(1)`$. Points of bounded distance to the boundary have these coordinates upon choosing the parameter bound large enough. For instance in a fixed large square of parameters around a nearest boundary point the map is within $`o(1)`$ of a rigid map, so its image contains the corresponding smaller disk by the winding number of the boundary. In these coordinates the signed depth is $`t+o(1)`$ by the same local estimate and bounded short arclength separation.

Use the band $`-a/2\le t\le ma+a/2`$ for the Voronoi cells of $`S`$, still cut at radius $`4/5`$ in the actual plane. Denote the resulting cells by $`V_z`$. All have area at least $`a-o(1)`$ uniformly. Otherwise take a failing subsequence centred at a nearby vertex. On each bounded window the band converges to the enlarged flat strip and the selected points converge along a further subsequence to separated points of the original flat strip. The Voronoi area converges by bounded convergence away from finitely many bisectors, circular arcs and edge lines. Only points within distance $`8/5`$ can affect a cell. The flat bound applies.

Make cuts at $`c_i=i+1/4`$ in the $`s`$ coordinate. Write $`N_i`$ for the number of centres in $`[c_i,c_{i+1})`$ and
```math
 E_i=\sum_{z:\ c_i\le s_z<c_{i+1}}(|V_z|-a)_+ .
```
All counts per interval and all areas are bounded by constants depending only on $`m`$. Let $`L_i`$ be the area across cut $`c_i`$ to the right from cells centred on the left, minus the area across it to the left from cells centred on the right. Use the same half-open convention for centres. Everything here uses local lifts of the cylinder, since cells have bounded diameter and parameter extent. The $`L_i`$ are uniformly bounded. The disjoint interiors of the cells, the area of a unit band interval and the centre assignment give
```math
 a(m+1-N_i)\ \ge\ E_i+L_i-L_{i+1}-o(1). \tag{2}
```
To check the signs, on restricting the cells to a band interval their total area is the sum of the assigned cell areas plus the net influx at its left cut minus that at its right cut. The error is uniform.

## Integer counting

For a sufficiently large fixed $`M`$, let $`G_i=\sum_{|j-i|\le M} E_j`$. Along any sequence with $`G_i\to0`$, the pattern near $`i`$ converges to (1) in its moving coordinates. To prove this, take a local limit. Every selected point well within the $`M`$-window has equality in the flat area bound. Each wall vertex forces the two neighbouring tips. An interior point of this first row has its lower neighbours at the prescribed angles, so its six unit neighbours include the next two sites of the second row. Continue up to row $`m`$, losing only bounded width at each step. No further sites fit on the resulting inner window, by the covering radius $`1/\sqrt3`$ of the equilateral triangles tiling it. This proves the assertion for any prescribed fixed window by initially taking $`M`$ sufficiently large. In particular, the cut areas $`L_i`$ converge to a common value $`L_*`$ of the flat array. No limiting centre is on the cut, and the cell areas on each side converge as before. Also $`N_i=m+1`$ eventually in such a sequence.

For clarity about uniformity, fix any desired local accuracy and neighbourhood and take $`M`$ as above. There is $`\delta>0`$ such that for all sufficiently large polygons every index failing that accuracy has $`G_i\ge\delta`$. Also the maximum of $`|L_i-L_*|`$ on $`G_i\le\eta`$ tends to zero as $`\eta\downarrow0`$ after taking the upper limit along the sequence. Both statements follow by contradiction from the preceding local argument.

Call $`i`$ good if $`G_i\le\eta`$, for a sufficiently small fixed $`\eta<\delta`$. If there is no good index, summing (2) and using $`\sum G_i=(2M+1)\sum E_i`$ gives $`r\ge c k`$ as needed. Otherwise split the cycle into half-open intervals $`[s,t)`$ between consecutive good indices, including the case of just one good index. Put $`B=2M+1`$ and $`l=t-s`$ with cyclic lifting. In any such interval,
```math
 \sum_{i=s}^{t-1} E_i\ge B^{-1}\sum_{i=s}^{t-1}G_i-G_s-G_t .
```
Indeed each outside contribution to the sum of the $`G_i`$ comes from one of the two end windows and has multiplicity at most $`B`$. Summing (2) on the interval, the total $`o(1)l`$ error is absorbed by half of the term $`B^{-1}\sum G_i`$ on the $`l-1`$ interior indices, with $`o(1)`$ left. Thus
```math
 a\sum_{i=s}^{t-1}(m+1-N_i)\ge
 \frac1{2B}\sum_{i=s}^{t-1}G_i
 -2\eta-|L_s-L_*|-|L_t-L_*|-o(1).
```
Choose $`\eta`$ so small and the polygons then so large that the last four subtractions total less than both $`a/2`$ and $`\delta/(4B)`$. The sum on the left divided by $`a`$ is an integer, hence nonnegative. If the interval has $`b\ge1`$ indices failing the accuracy, the left side is at least $`\delta b/(4B)`$. Summing proves the claims. In the equality case take arbitrarily small fixed accuracies. Matching to the resulting grid is unique for small errors by separation and by the local triangular limit. This gives uniform indexing on the entire cycle.
