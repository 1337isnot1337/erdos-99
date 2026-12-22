> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/GRAINS.md) · source SHA-256 `738aeee3c32a445dc9b46d41357ec440579f233a897827552d0b2d29a0184bf7`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Orientations in a disk and at its perimeter

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

The main point is an estimate for **whether** two orientations differ, independent of the size of their angle. It is a consequence of the disk comparison of rotations used by Mikarmk in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/logarithmic-bound.md and proved in §2 of [INCREMENT.md](INCREMENT.md).

## 1. Setting and claims

Let $`a=\sqrt3/2`$. Consider saturated unit-separated sets of diameter $`D\to\infty`$ and cardinality at least $`\pi D^2/(4a)-O(D)`$ whose convex hull $`K_D`$ has unit sides. Saturation here just requires that all of $`K_D`$ be covered by closed unit disks about the sites. We can always enlarge such a packing in the fixed hull until this is true. By §2 of [BOUND.md](BOUND.md) there is a Delaunay triangulation with radii at most one, and writing $`E_T=|T|-a/2`$ and $`e_T=\sum_{v\in\partial T}(|v|-1)`$, we have
```math
 \sum_T (E_T+e_T)=O(D).
```
Translate and rescale by $`1/D`$ so the hulls converge to the closed disk with interior $`U=B(0,1/2)`$. For each triangle let $`b_T`$ be its barycentre in original units and $`Q_T`$ the rotation in the polar decomposition of the positive affine map to a unit equilateral triangle in the standard triangular lattice. The **physical** orientation $`q_D`$ on its rescaled interior is the inverse of $`Q_T`$ modulo multiples of $`\pi/3`$. Use the sixth power to embed this quotient circle into the complex unit circle. Values on triangle boundaries are immaterial. Write
```math
 \nu_D=D^{-1}\sum_T e_T\delta_{b_T/D},\qquad
 \rho_D=D^{-1}\sum_T E_T\delta_{b_T/D}.
```
On a common subsequence the two measures converge weakly to finite measures $`\nu,\rho`$ on $`\overline U`$, and the orientations converge strongly locally in $`L^1(U)`$ to $`q`$. Then the following statements hold.

* $`q`$ takes only countably many values up to a null set. Its level sets partition the disk into sets whose relative perimeters sum to at most $`C\nu(U)`$. In particular this bound ignores mass of the limiting measure situated on the circle.
* For arclength-almost every $`u\in\partial U`$ there is a value $`q_*(u)`$ among those countably many with
```math
 \lim_{r\downarrow0} r^{-2}|\{x\in U\cap B(u,r):q(x)\ne q_*(u)\}|=0. \tag{1}
```
Consequently almost everywhere the projection of the corresponding triangular lattice on the inward normal is dense. In the frame at the tangent, almost everywhere no nonzero dual vector has integer horizontal component.
* This trace gives a lower bound on the defect measure specifically supported on the limiting circle, in §5 below.

These statements concern first taking the disk limit at fixed relative scales, then approaching its boundary. This order of limits matters. The orientation at infinity after first taking a limit on the scale of one site, as in [TAIL.md](TAIL.md), could be different.

## 2. The good centres

Weak compactness of the measures follows from the mass bound. The jump of $`q_D`$ across a common side is at most $`C(e_T+e_{T'})`$ by the local comparison of the polar rotations. Multiplication by the side length in the rescaled variables gives bounded variation on compact subsets of $`U`$. BV compactness and a diagonal subsequence give the asserted strong local limit.

We use a small absolute number $`\lambda>0`$, fixed below. On the common set of Lebesgue points of $`q`$ inside $`U`$, call $`x`$ good up to $`r`$ if
```math
 \overline B(x,8r)\subset U,\qquad
 \nu(\overline B(x,t))\le\lambda t\quad(0<t\le8r).
```
Almost every $`x\in U`$ is good for some $`r`$ by differentiation of the finite measure with respect to area.

**Comparison.** Two points good up to $`r`$ at distance at most $`r/2`$ have exactly the same orientation value.

Here are the details. Let $`\delta`$ be the small absolute constant for the disk comparison in (3) of the increment note. For a given good point $`x`$ we will find points $`z_D`$ approaching $`x`$ with
```math
 q_D(z_D)\to q(x),\qquad \mu(B(Dz_D,l))\le\delta l\quad(1\le l\le Dr),
 \qquad \mu(B(Dz_D,R_D))=o(1),\quad R_D\to\infty .
 \tag{2}
```
Here $`\mu`$ counts $`e_T`$ for all triangles meeting its argument, in original units. Use $`R_D=D^{1/4}`$. Fix $`s<r/10`$ first and seek a point in $`B(x,s)`$.

For $`sD\le l\le Dr`$ the mass bound in (2) holds eventually for every point there. Indeed the triangles meet the disk only with barycentres within $`s+l/D+2/D`$ of $`x`$. Bound these masses by weak convergence on the finitely many closed disks of radii $`4\cdot 2^i s`$ for $`2^i s\le r`$, $`i\ge0`$, choosing $`2^i s\le l/D<2^{i+1}s`$. This works if $`5\lambda<\delta`$.

For $`1\le l<sD`$ a violating point $`z`$ gives a disk centred on it of rescaled radius $`3l/D`$ of $`\nu_D`$ mass greater than $`\delta l/D`$. Select disjoint such closed disks with their fivefold enlargements covering all such points by the covering lemma. Since all disks lie in $`\overline B(x,4s)`$, the sum of their radii is at most $`3(4\lambda s+o_D(1))/\delta`$. Hence bad centres have area at most $`C(\lambda/\delta)s^2+o_D(1)`$, by the maximum radius bound $`3s`$. Choose $`\lambda`$ sufficiently small compared with $`\delta`$ to make this less than a quarter of the disk area. By integration the mean unscaled mass $`\mu(B(Dz,R_D))`$ on a fixed bounded region of $`z`$ is $`O(R_D^2/D)=o(1)`$ in the sense that its integral is of this order. We may require this mass to be at most $`D^{-1/8}`$ at a further loss $`o_D(1)`$. Finally $`q_D`$ converges in measure on this disk, and $`x`$ is a Lebesgue point. First choosing $`s`$ sufficiently small for any fixed accuracy in $`q`$, then $`D`$ sufficiently large, and diagonalizing proves (2).

The rotation assigned at radius $`R_D`$ agrees up to $`o(1)`$ with the inverse of $`q_D(z_D)`$ by the small-total-mass case in the increment note. The assigned rotations at that radius and at $`Dr`$ differ by $`O(1/R_D)`$, by summing the comparison at doubling radii and using the final pair of comparable radii. For two good points as in the comparison, the two disks of radius $`Dr`$ overlap in a disk of radius at least $`Dr/8`$ for all sufficiently large $`D`$. Their assigned rotations differ by $`O(1/(Dr))`$. This proves the claim.

## 3. Level sets

Cover the good points at each fixed dyadic $`r`$ by countably many squares of diameter at most $`r/2`$. On the good subset of each square there is at most one orientation. Countability follows by taking the union over scales.

For any compact $`V\subset U`$ and a translation $`h`$ with $`r=2|h|`$ sufficiently small, the comparison gives
```math
 |\{x\in V:q(x+h)\ne q(x)\}|\le C|h|\,\nu(U). \tag{3}
```
Indeed each point counted has either $`x`$ or $`x+h`$ bad up to $`r`$, modulo a null set. A failure of the mass test is covered by the same selection of disks as above, this time with radii at most $`8r`$ and sum at most $`\nu(U)/\lambda`$. The estimate holds with $`\nu`$ restricted to the $`20|h|`$ neighbourhood of $`V`$. For the detailed count, testing $`x+h`$ requires radius at most $`16|h|`$ plus the initial shift.

For any finite list of distinct orientation values, the sum of the absolute differences of their level indicators at $`x,x+h`$ is at most twice the indicator in (3). Test finite difference quotients in each coordinate against arbitrary smooth compactly supported scalar functions bounded by one, one for each level, and take the limit. Bounding the two coordinate variations this way and increasing the finite list gives the claimed bound on total perimeter.

## 4. Trace at the circle

For almost every $`u\in\partial U`$,
```math
 \nu(B(u,r)\cap U)=o(r).
```
Indeed restrict $`\nu`$ to the open disk and then differentiate with respect to arclength measure on the circle. Equivalently the exceptional points with upper ratio exceeding a fixed number are covered at arbitrarily small scales by the fivefold expansions of disjoint disks. The sum of their radii is bounded by a constant times the mass in the corresponding open inner collar, which tends to zero.

For such a $`u`$, take $`s=2^{-j}`$ small, $`n=-2u`$ the inward normal, and orthogonal tangential unit vector $`t`$. In the rectangle
```math
 u+xn+yt,\qquad s/4<x<2s,\quad |y|<2s
```
the distance to the boundary is at least $`s/5`$ eventually. Put $`r_0=s/100`$. Except for area $`o(s^2)`$ the points are good up to $`r_0`$. Indeed the covering argument here uses only mass in $`B(u,5s)\cap U`$. Partition the rectangle into a fixed finite grid of comparable small rectangles having diameters at most $`r_0/5`$. Every cell has a good point since the area of each is a fixed positive multiple of $`s^2`$. Good points in adjacent cells have equal orientation, so the rectangle has one value outside area $`o(s^2)`$. Overlap in a fixed fraction of the area gives the same value on all successive dyadic rectangles. Call the resulting value $`q_*(u)`$. Measurability follows by taking limits of averages. The assertion holds equally on every fixed enlargement $`\epsilon s<x<2s`$, $`|y|<2s`$, $`0<\epsilon<1/4`$, by reducing the good radius and comparing with the original rectangle. The part with $`0<x\le\epsilon s`$ has area at most $`4\epsilon s^2`$. Letting $`\epsilon\downarrow0`$ gives (1) for dyadic and consequently for all radii.

For each of the countable values of $`q_*`$, each nonzero vector of its dual lattice has prescribed integer projection on the tangent at only finitely many points of the circle for each integer. This proves the exclusions in §1. A discrete height group would give a nonzero dual vector with tangent projection zero.

## 5. Angular estimates which can depend on the trace

Take a continuous odd real function $`F`$ of vectors of lengths in $`[1,2]`$ such that
```math
 \left|\sum_{v\in\partial T}F(v)\right|\le C_F E_T \tag{4}
```
on all counterclockwise admissible triangles (sides at least one and radius at most one). On the six unit vectors of a triangular lattice at orientation $`q`$, $`F`$ agrees with a linear form $`L_q`$ by the equality on equilateral triangles. These forms depend continuously on $`q`$. Let $`t(u)`$ be the positively oriented tangent at the circle. Then
```math
 \boxed{\qquad C_F\rho|_{\partial U}\ \ge\
 |F(t(u))-L_{q_*(u)}(t(u))|\,d\ell(u).\qquad} \tag{5}
```
For a countable family with positive constants the pointwise supremum after division by $`C_F`$ is allowed. For example take all rotations through rational angles of any finite family, hence the supremum over all rotations by continuity.

To prove this, use a nonnegative $`C^2`$ function $`\phi`$ of the rescaled position. Weight each directed edge of the original triangulation by the mean of $`\phi`$ along it, and sum its weighted $`F`$ values. Divide by $`D`$. Opposite sides on shared edges cancel, leaving a sum tending to $`\int_{\partial U}\phi F(t)\,d\ell`$. Here the edges on the hull are unit, converge to the tangents locally uniformly by the narrowing of the support angles, and the rescaled arclengths converge by angular parametrization. On each triangle subtract the same sum for $`L_{q_D(T)}`$. Its contribution after division by $`D`$ is exactly
```math
 \int_{T/D}d\phi\wedge L_{q_D(T)}
```
by Green's formula in rescaled coordinates. On the difference $`F-L_{q_D(T)}`$ the change in using $`\phi(b_T/D)`$ as common weight is $`o(1)`$ after total summation. In fact the error per triangle including the division by $`D`$ is at most $`C_\phi D^{-2}`$ times the maximum difference on its edges. The latter is bounded, tends uniformly to zero as $`e_T\to0`$, and only $`O_\eta(D)`$ triangles have $`e_T>\eta`$ for any fixed $`\eta>0`$. The constant-weight sum is controlled by (4) since the linear form has zero circulation. Taking the limit gives
```math
 \left|\int_{\partial U}\phi F(t)\,d\ell-
             \int_U d\phi\wedge L_{q(x)}\right|\le C_F\int \phi\,d\rho .
```

Take $`\phi(x)=w(x)\chi((1/2-|x|)/s)`$, where $`w`$ is smooth nonnegative and $`\chi`$ is smooth, one on $`(-\infty,0]`$, zero on $`[1,\infty)`$, and nonincreasing. The term in $`dw`$ tends to zero. In the other integral one may replace $`L_{q(x)}`$ by $`L_{q_*(x/(2|x|))}`$ with error $`o(1)`$. To see this, integrate (1) over $`u`$ with $`r=3s`$. This gives $`o(s^2)`$ total area times arclength of discrepant pairs $`(x,u)`$ with $`x`$ in the collar and $`u`$ within arclength $`s`$ of the radial projection of $`x`$. Replacing $`q_*(u)`$ there by the trace at that projection in the continuous bounded linear-form field costs another $`o(s^2)`$ by translation continuity in $`L^1`$ on the circle. Dividing by $`2s`$ gives $`o(s)`$ for the integrated linear-form discrepancy in the collar, as required. The outward derivative of the cutoff has integral one, giving $`\int_{\partial U} w L_{q_*}(t)\,d\ell`$ with the indicated orientation. The right side converges by bounded convergence. Using either sign of the difference yields (5).

In particular an interior grain ending on a curved portion of the boundary cannot avoid a surface cost by choosing one constant orientation which agrees with the wall along that portion. There is no assertion here that a particular microscopic neighbourhood already has this interior orientation, or that the coefficient supplied by (5) is sufficient to prove Erdős 99.

## 6. A consequence for the other order of limits

The angular estimate also applies to the orientation $`\alpha`$ at infinity of the random typical wall limit $`S`$ of [TAIL.md](TAIL.md). This is a separate application. Put $`e=(1,0)`$ and use $`d,\sigma`$ from [SURFACE.md](SURFACE.md). Almost surely,
```math
 a C_F d\ge |F(e)-L_\alpha(e)|. \tag{6}
```
Indeed choose a smooth weight one at zero, constant on $`[0,1]`$ and zero above 2. Use this weight at heights divided by $`T`$, on the half-plane triangles in the tail note. Restrict first to $`|x|\le NT`$ with $`T`$ dyadic, including triangles by barycentre. Divide sums by $`2NT`$. At the vertical sides the end costs are $`O(1/N)`$ by bounded counts. As in §5, replace the edge weights by triangle-centre weights for $`F-L`$. The error is $`o_N(1)`$ as $`T\to\infty`$ for fixed $`N`$ by the finite mean column mass and the pointwise ergodic theorem. The integrated linear-form term uses only $`T<y<2T`$, where the orientation tends in relative measure to $`\alpha`$ by the tail proof, so it tends to $`L_\alpha(e)`$ for a cutoff with bottom value one. The same conclusion follows by integrating first in $`y`$. The bottom contribution tends to $`F(e)`$. The mean weighted triangle mass tends to $`ad`$ by (1) and the column argument of §1 of the surface note, for cutoff values in $`[0,1]`$. First let $`T`$ tend to infinity, then $`N`$. This proves (6).

In particular the lattice at infinity of $`S`$ **cannot have a vertical unit vector** with positive probability. Indeed this corresponds to $`\alpha=\pi/6`$ modulo $`\pi/3`$. Take the verified $`F`$ of (3) in [BOUND.md](BOUND.md) with $`t=0`$. A harmonic of order $`6j+1`$ on the six unit directions of the other lattice agrees with the restriction of $`e^{6ij\alpha}v`$ and one of order $`6j-1`$ with $`e^{6ij\alpha}\overline v`$, apart from the given real coefficients and taking real parts. Thus
```math
 F(e)-L_\alpha(e)=\sum_{j=1}^3 A_j(1-\cos(6j\alpha)),\qquad
 (A_1,A_2,A_3)=10^{-8}(10588190,673980,1123320).
```
At $`\alpha=\pi/6`$ (6) requires
```math
 ad\ge \frac{2(10588190+1123320)}{101100000}>0.231 .
```
But the primitive horizontal period is $`\sqrt3`$. The comparison with the clipped lattice after artificial rows in §3 of the surface note gives $`\sigma\ge1/(2\sqrt3)`$, so $`ad\le (\sqrt3-1)/4<0.184`$. The contradiction uses the irrationality of the period. No interval of angles around this one has been excluded by continuity since the lower bound for $`\sigma`$ depends discontinuously on the lattice period.

## 7. Defect in excess of the radial estimate

Take the same $`F`$. With $`R=1/2`$ in the rescaled frame, use §3 of the bound note including its variable weights. In those sums use the signed triangle contributions before estimating by absolute values. After division by $`D`$, take a further subsequence of the signed measures with these masses at the triangle barycentres. The local error in freezing the rotation and radial factor is bounded in total by $`o(1)`$ after division by $`D`$, as proved there. Call the limit $`\zeta`$. We have
```math
 \zeta(\overline U)=\pi\sum_j A_j,\qquad
 |\zeta|\le C_F (2|x|)^{1/5}\rho,
 \qquad
 \zeta|_{\partial U}=\sum_j A_j(1-\cos(6j\beta))\,d\ell. \tag{7}
```
Here $`\beta`$ is the angle of $`q_*`$ relative to the tangent. For the trace identity use the same collar weighting as in §5. On any fixed collar away from zero the weights are smooth. The weighted linear forms for a fixed orientation have zero curl by the exact differential in the bound note. Thus after the additional multiplication by the collar cutoff and $`w`$, the derivative term involves only the derivative of this additional factor. All sides in the total sum cancel with the same variable factors. The boundary values of the nonconstant radial factor are one. This proves (7).

As a consequence the coefficient in (1) of the bound note is separated by a positive constant from the optimal coefficient for unit-sided hulls. Indeed if a sequence approached that coefficient its total $`\rho`$ mass would have to be $`\pi\sum_j A_j/C_F`$ with no area deficit on that scale, by the identity there. Then (7) forces $`\rho(U)=0`$. The long-side neighbour argument of the bound note gives $`\nu\le C\rho`$ locally, hence $`q`$ is a single orientation almost everywhere by §3 and connectedness. In that case $`\beta`$ is uniformly distributed modulo $`\pi/3`$ on the circle. Use now a rotated copy of the same $`F`$ in (5), choosing the rotation at each boundary point. For a rotation parameter $`z`$ of the *argument* measured from tangent coordinates the signed discrepancy in (5) is
```math
 f(z,\beta)=\sum_{m=6j\pm1} c_{m0}
 \big(\cos(mz)-\cos(mz+6j\beta)\big).
```
This is seen by evaluating the harmonics on the six physical unit directions. At $`z=0`$ we recover the density in (7), while
```math
 \partial_z f(0,\beta)=\sum_{m=6j\pm1} m c_{m0}\sin(6j\beta)
```
is a nonzero trigonometric polynomial. On a set of positive measure a rational change of $`z`$ therefore strictly improves the discrepancy. This contradicts equality of the total masses. Compactness proves the assertion with some unspecified constant. In fact $`\beta`$ has a distribution absolutely continuous with respect to angle even for a varying countable trace by §4, so the last argument alone suffices to contradict equality, without needing to prove constancy in the equality case.
