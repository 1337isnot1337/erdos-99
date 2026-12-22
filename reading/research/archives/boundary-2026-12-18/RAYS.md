> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/RAYS.md) · source SHA-256 `ff2e9541b696a0c713f6f0da5b77b409639bdc4abbecbe8a41e79aa1434f85be`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Square-summable rotations in strips of fixed width

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This strengthens the bulk approximation of [TAIL.md](TAIL.md). It controls even the sites in a fixed-width strip about a ray. For the position we first get the phase component along the ray when it is a dual direction.

## 1. Statement and notation

Use a typical flat limit $`S`$ with the Delaunay triangles, reference lattice $`\Lambda`$, piecewise affine maps $`F_U`$, matrices $`A_U`$, polar rotations $`Q_U`$ and errors $`e_U`$ of the tail note and [INCREMENT.md](INCREMENT.md). Write $`B=B_\infty`$ for the limiting rotation taking physical to reference coordinates, $`\mathcal L=B^{-1}(u+\Lambda)`$ for the limiting lattice. Choose a measurable representative for the orientation modulo $`\pi/3`$. For the signed angle $`\theta_U`$ of $`Q_U B^{-1}`$ choose the representative closest to zero modulo $`\pi/3`$. Write $`\theta`$ for this piecewise constant scalar. For any fixed real $`s`$ and $`R<\infty`$,
```math
 \boxed{\quad
 \sum_{U:\,U\cap\{y\ge 1,\ |x-s y|\le R\}\ne\varnothing}
 (e_U+\theta_U^2)<\infty
 \quad}\tag{1}
```
almost surely. One may also take any $`s`$ measurable with respect to the invariant quantities of the law, on its event of finiteness. The event of probability one can depend on the choice of the slope rule. All finite widths can be used at once.

For every $`k\in\Lambda^*\setminus\{0\}`$ put $`v=B^t k`$. On $`v_y\ne0`$ take $`s=v_x/v_y`$. At sites $`p\in S`$ with $`|p_x-s p_y|\le R`$,
```math
 \exp(2\pi i v\cdot p)\longrightarrow \exp(2\pi i k\cdot u)
 \qquad(p_y\longrightarrow\infty).\tag{2}
```
The conclusion concerns one scalar phase, with no requested tolerance on a second component. It includes rays along any of the nonhorizontal unit lattice directions, since twice the corresponding unit vector is dual. In particular the lattice positions in the projection are constrained along a countable collection of such rays.

## 2. Centres where the phase is coherent on all scales

For fixed nonzero $`k_0\in\Lambda^*`$ from the six shortest dual vectors, use the field
```math
 \psi(x)=\chi(\theta_U)\exp(2\pi i k_0\cdot(Bx-F_U(x)))\qquad (x\in U),
```
with the smooth cutoff of the increment note, matching the branch of $`F_U`$ to $`B`$. This definition is insensitive to reference translations. On each open triangle,
```math
 \partial_w\psi=2\pi i\psi\, k_0\cdot (B-A_U)w,\qquad |A_U-Q_U|\le C e_U, \tag{3}
```
and the jumps of $`\psi`$ and the change of angle modulo $`\pi/3`$ at an edge are $`O(e_U+e_{U'})`$. For the field, use branches agreeing along the edge whenever either cutoff is nonzero and errors are small. For large errors boundedness suffices.

Fix a sufficiently small constant $`\eta>0`$ to be specified. A centre $`z=(x,y)`$ of height $`y\ge 8`$ is called good if for **every** $`1\le r\le y/4`$ there is $`c_r`$ of modulus one with
```math
 \dashint_{B(z,r)}|\psi-c_r|\le\eta .\tag{4}
```
The constants may vary with radius and centre. The set of good centres is measurable (use continuity of integrals and a countable dense family of radii) and commutes with horizontal integer shifts: the field only acquires a constant phase factor.

We claim that for each fixed $`s`$ as in (1), every centre in its fixed-width strip is good above some finite random height. We also have $`e_U,|\theta_U|\to0`$ uniformly there. To see this let $`T`$ be dyadic, and use the strip at heights $`[T,2T]`$. For each fixed $`\delta>0`$, almost surely all the centres there eventually satisfy
```math
 \mu(B(z,l))\le \delta l\qquad(1\le l\le y/4),\tag{5}
```
where $`\mu`$ is the sum of $`e_U`$ over triangles meeting the ball. Indeed restrict first to $`|s|\le S_0`$. Project the triangle masses from $`T/3\le y_U\le 4T`$ onto the axis $`x_U-s y_U`$ using their barycentres. If (5) fails then at least $`\delta l`$ mass projects within distance $`C_{R,S_0}l`$ of zero. This defines a stationary random measure for integer shifts, also on restricting the law to the invariant event in question. Its mean per unit length is bounded by the mean $`e`$ mass in the indicated height band per unit horizontal length before projection. To see equality for a half-open unit interval one can sum all integer translates of the original unit strip and use the partition of the line by unit intervals after each individual projection. The one-dimensional maximal inequality gives probability at most $`C_{R,S_0}/\delta`$ times this mean. For example average over many integer translates of the origin, enlarge the projected intervals by one for their unit neighbourhoods, apply the ordinary interval covering bound, and let the averaging length tend to infinity at fixed $`T`$ (all tested radii are bounded). These probabilities are summable over $`T`$ by (2) of the tail note. Take countably many $`\delta\downarrow0`$ and integer $`S_0,R`$.

Now the disk lemma in the increment note gives rotations $`B(z,r)`$ with the six shortest average phase moduli tending to one uniformly on these disks. We use $`B(z,r)`$ also for a disk when the meaning is clear. For two nested comparable radii the rotations differ by $`o(1/r)`$ modulo symmetry, by the improved overlap comparison in §2 of the tail note. At radius $`y/4`$ compare to the macroscopic mesh there, again with overlap containing a disk of comparable size. There is such a mesh on a fixed enlarged rectangle, with finitely many disks of fixed radius ratios, and the $`o(1/T)`$ comparison to $`B`$ holds there. Consequently telescoping over doubling radii gives
```math
 \operatorname{dist}(B(z,r),B) = o(1/r)\quad\text{modulo symmetry}
```
uniformly over all the radii in question. Align the representative to $`B`$. Replacing the disk rotation by $`B`$ changes the exponential up to a constant by $`o(1)`$ throughout the disk by centring at $`z`$. The cutoff changes by $`o(1)`$ as well, with a branch change harmless where the cutoff vanishes. Thus the mean modulus for $`\psi`$ tends to one, proving (4) by the mean squared deviation from its normalized mean.

At fixed neighbourhood size the total error tends to zero by (5). The rotations tend uniformly to $`B`$ modulo symmetry too. For instance apply the small-total-error conclusion of the disk lemma at any large fixed radius, let $`T`$ grow first, then let the fixed radius grow. This proves the claims.

## 3. Counting angle bands

Here is the local estimate used to sum the rotations, rather than just prove their convergence. Choose $`t_0>0`$ small enough that $`4t_0<\pi/18`$ and consider the dyadic values $`t=t_0 2^{-j}`$ for $`j\ge0`$. First consider the positive bands $`t\le\theta\le2t`$. Choose nonnegative Lipschitz cutoffs $`f_t,g_t`$ of the angle, bounded by one, as follows.
* $`f_t=1`$ on this band, with support in $`[3t/4,5t/2]`$.
* $`g_t=1`$ on the support of $`f_t`$, with support in $`[t/2,4t]`$.
* Both Lipschitz constants on the angle circle are at most $`C/t`$.

Use fixed rescaled piecewise linear cutoffs. Write $`f,g`$ for their values on the triangulation. Define a positive measure $`\nu_t`$ as the sum of the following:
* in each triangle with $`g>0`$, its area measure times $`e_U`$,
* on every common edge with $`g>0`$ on at least one side, its length measure times $`e_U+e_{U'}`$.

There is a common bound for the number of bands contributing at any triangle or edge. In particular, writing $`V^{+4}`$ for the four-neighbourhood, we have
```math
 \sum_t \nu_t(V)\le C\mu(V^{+4}),\qquad
 t\big(|Df|+|Dg|\big)\le C\nu_t .\tag{6}
```
Here $`|Df|,|Dg|`$ are the variation measures, the lengths times the absolute jumps. The second bound uses the angle comparison at edges. It is essential to charge only the bands actually met at the triangles on one or both sides, even if the angle jumps across many bands.

Let $`A`$ be a sufficiently large fixed constant, $`r=A/t`$. For a good centre $`z`$ with $`r\le y/4`$ put $`D_r=B(z,r)`$. We claim
```math
 t^2 |\{x\in D_r:t\le\theta(x)\le2t\}|\le C_A \nu_t(D_r).\tag{7}
```
We may use the open disk in both terms. If the average of $`f`$ is at most $`1/2`$, the Poincaré inequality for variation on this disk gives the claim at once, since the indicated set contributes at least half its area to $`\int|f-\bar f|`$ and
```math
 t^2 r |Df|(D_r)\le C A \nu_t(D_r).
```
For this inequality on a disk one can integrate differences along segments between two points. On either half of a segment the change of variables in the nearer endpoint has inverse Jacobian at most four and the length is bounded by $`2r`$. This gives the bound for smooth functions and then for the piecewise constant functions by smoothing from smaller concentric disks and taking a limit.

Otherwise $`g`$ has mean at least $`1/2`$. Use a smooth real cutoff $`0\le\zeta\le1`$ supported inside the disk, one on the concentric disk of radius $`0.95r`$, with $`|\nabla\zeta|\le C/r`$. Thus $`\int\zeta g\ge |D_r|/3`$. Choose the unit vector $`w=B^t J k_0/|k_0|`$. On the support of $`g`$, where $`\chi=1`$, formula (3) gives
```math
 \partial_w\psi=2\pi i\psi\left(|k_0|\sin\theta + O(e_U)\right)
```
on triangle interiors. Multiply by $`\overline{c_r}\zeta g`$, integrate and take imaginary parts. Since $`\sin\theta`$ is between fixed positive multiples of $`t`$ and the mean deviation in (4) is small, the integral is at least
```math
 c t|D_r|-C\eta t |D_r|-C\nu_t(D_r).
```
Integrating instead by parts on the triangles, the absolute value is bounded by
```math
 C r+C|Dg|(D_r)+C\nu_t(D_r).
```
Indeed the jump of the field contributes only on edges with $`g>0`$ on one side, and the other jump terms are bounded by $`|Dg|`$. Take $`\eta`$ small, then $`A`$ large to absorb the first error in each comparison. This gives $`t|D_r|\le C\nu_t(D_r)/t`$, proving (7). Reflected cutoffs and the opposite imaginary part give the same result on the negative bands.

## 4. Summing in the stationary law

At heights $`H\le y\le2H`$ for dyadic $`H`$ and $`4A/H\le t\le t_0`$, tile a strip of horizontal length $`L`$ by squares of side $`r/4`$ that meet it. In each square containing good centres of this height band choose one, and use (7) on its disk. The disks cover all such centres, have bounded overlap independent of the parameters for this $`t`$, and lie inside $`H/2\le y\le3H`$ in a horizontal interval enlarged by $`O(H)`$. Thus $`t^2`$ times the good area occupied by the angle band is bounded by $`C_A`$ times the total $`\nu_t`$ in that enlarged rectangle. The estimate is pointwise and does not require a measurable selection of the centres. Summing (6) over the bands actually tested bounds the integral of $`\theta^2`$ on the good set with $`8A/H\le|\theta|\le t_0`$. Smaller angles contribute $`O_A(L/H)`$.

Take expectations, divide by the integer $`L`$ and send $`L\to\infty`$ at fixed $`H`$. By stationarity, the result for the integral per horizontal unit is
```math
 \mathbb E\int_{[0,1)\times[H,2H]} \theta^2
 \mathbf 1_{\{\text{good},\, |\theta|\le t_0\}}
 \le C_A/H+C_A\mathbb E\sum_{0\le x_U<1,\ H/3\le y_U\le4H} e_U .
```
The right sides are summable. The integrands on the left are translation-equivariant under integer shifts. The projection argument of §2, or partition into translated horizontal unit intervals at each height, therefore gives almost sure integrability in every fixed-width strip of the stated slope. By §2 every point of each slightly enlarged strip at sufficiently large height is good with small angle. Every triangle meeting the strip lies in a fixed enlargement, and has area at least $`a/2`$. This gives (1) for the angles. The same statement for the $`e_U`$ terms follows directly by projection of their barycentres and the finite expectation from the tail note.

## 5. Longitudinal phase

Now use the field $`\psi_k`$ with $`k`$ as in (2), keeping the same $`B`$. Work on the invariant event that $`s=v_x/v_y`$ is finite, restricting $`|s|`$ to any fixed bound. In a fixed enlargement of the desired strip, all large-height triangles have cutoff one. There (3) gives
```math
 |\partial_{v/|v|}\psi_k|\le C_k(1-\cos\theta+e_U)
 \le C_k(\theta^2+e_U).
```
The integrated absolute derivative along a line of this slope in the strip is finite by (1), since each triangle has diameter at most two. Jumps contribute a finite amount as well. One can use a line avoiding all vertices and coincident edges by changing its intercept inside the strip. The field converges to a unit complex number along the line. All locations in the strip have the same limit, uniformly at large heights: on fixed-length transversal segments the gradient is $`O_k(|\theta|+e_U)`$, jumps are $`O_k(e_U+e_{U'})`$ and only boundedly many triangles are met. The last assertion follows by separation and bounded triangle diameters. The fields may be taken with either trace at edges.

The limit is $`\exp(2\pi i k\cdot u)`$. Indeed the absolute difference from this value is equivariant under integer changes of root. Along a strip of width one and height between $`T`$ and $`2T`$, its mean therefore has the same expectation as over $`[0,1)\times[T,2T]`$, also after restriction to the indicated invariant event. To justify the possibly random slope use the projection identity in §2 for the density given by this bounded difference, with the same $`s`$ for every translated root. The latter expectation tends to zero along dyadic $`T`$ by (3) of the tail note on a rectangle of width $`2T`$ and stationarity. Bounded convergence now identifies the strip limit. At every site $`F_U(p)\in\Lambda`$, so the asserted phase is precisely (2).

There is an unwrapped version. In a sufficiently high part of the strip one may consistently choose the reference maps along successive crossed triangles, with common edges mapping to the same edge and rotation branches near $`B`$. They are consistent on the strip, by continuation across a convex region with small angle errors at each vertex and hence degree six there. On a line as above the real function $`k\cdot(Bx-F_U(x))`$ converges with finite total variation at large heights. This follows by (3) for the exponent on each segment and exact agreement across edges. Thus the limiting projection is specified modulo an integer by (2), even if there is no a priori choice of lift of $`u`$.

The argument does not assert square summability of position errors, integrability of the unsigned angle, or exact lattice membership of any site. In particular exact contact constraints in the pinning argument require separate reasoning.

## 6. Uniform approximation on transverse cuts

Here is one way to recover both coordinates using (2). Choose two linearly independent reference dual vectors which form a lattice basis, with physical images $`v_i=B^t k_i`$ having $`v_{i,y}\ne0`$. One can always do this, by adding one basis vector to the other in case of a horizontal vector, and the choice can be orientation-measurable. Put $`s_i=v_{i,x}/v_{i,y}`$. On an event of full probability we have the following stronger form of agreement along cuts.

Let $`0<c<C`$ be fixed. In $`|x|\le CT`$, $`cT\le y\le CT`$, take a curve segment of length $`O(T)`$ parametrized by arc length, such that on the entire segment both coordinates $`x-s_i y`$ are strictly monotone with inverse Lipschitz constants bounded by $`K<\infty`$. Then in any strip of fixed width about that segment only $`o(T)`$ sites have distance more than $`\epsilon`$ from the reference lattice $`\mathcal L`$. Likewise only $`o(T)`$ lattice nodes there have distance more than $`\epsilon`$ from a site. The estimates are uniform over the segments, which may depend on the sample. In particular this includes **all straight segments**, since one can select a different basis for each of finitely many cones of directions, avoiding the relevant parallels and horizontal vectors. Indeed at any direction there is a basis avoiding those two lines, by elementary integer changes of basis. The same pair then works in an open neighbourhood with fixed quantitative bounds, and compactness suffices. All countably many individual reference basis choices and integer bounds can be handled simultaneously.

Here are details. For each family of parallel rays, mark integer intercepts $`l`$ such that somewhere at height $`y\ge H`$ within $`|x-s_i y-l|\le R'`$ the angles, errors or absolute difference in (2) for the field $`\psi_{k_i}`$ exceed a small fixed tolerance. Take $`R'`$ large enough to include the proposed strip plus all triangles meeting it and their two-unit neighbourhoods, allowing for the slopes. Use integer $`R'`$ and rational tolerances. These intercept marks are stationary, and by §§2 and 5 they decrease to the empty set almost surely. By the two-sided ergodic theorem followed by conditional monotone convergence, the number of marked intercepts in $`[-C'T,C'T]`$ for $`H=cT`$ is $`o(T)`$ for every fixed $`C'`$. More explicitly, first use each fixed integer $`H`$ and then let $`H`$ increase. This also applies to nonergodic laws.

Assign pieces of the segment to integer cells of either coordinate by its integer part. Each such piece has length at most $`K`$ and its fixed neighbourhood meets boundedly many sites and lattice nodes. All relevant intercepts are in a range of length $`O(T)`$ about zero for fixed slopes. Away from the $`o(T)`$ exceptional pieces the two torus coordinates of each site in range are within the prescribed tolerances of the two limiting values. Since the chosen vectors form a dual basis this gives closeness to $`\mathcal L`$. Conversely the triangle containing a specified lattice node on a good piece has all three vertices close to lattice sites and shape near equilateral. For small tolerances the matched lattice sites form a unit face, which has no other lattice node in a small fixed neighbourhood. The specified node must therefore be among its three vertices up to the chosen error. This proves the two counts. The constants $`c,C,K`$ and the strip widths can throughout be restricted to a countable collection of bounds.

For a deterministic height $`h\to\infty`$, an additional consequence in the stationary law is convergence in probability of the packing in a fixed-radius window centred at $`(0,h)`$ to the reference lattice in the same window, testing distances to the whole other set. Indeed, the bad intercept sets have probabilities tending to zero, and the intercepts required for those windows differ from fixed ones by integer translations depending only on $`h`$ and the invariant directions. Such translations preserve the law, by partition according to the translating integer. No choice of random subpopulation or dyadic averaging is required.

## 7. Ascending contact paths in the nonhorizontal case

Suppose the limiting orientation has **no horizontal unit direction**. The three upward directions of the lattice then have finite slopes $`dx/dy`$ with extremes $`m_-<0<m_+`$. Consider any infinite strictly height-increasing path of unit edges from a fixed site, reaching unbounded heights, and parametrize the polygonal line by height, $`(X(y),y)`$. Such paths exist starting from the wall sites in the pinned graph of [FIELD.md](FIELD.md). Almost surely, simultaneously for all choices of path from each fixed site,
```math
 m_-\le \liminf_{y\to\infty}X(y)/y
 \le\limsup_{y\to\infty} X(y)/y\le m_+ .\tag{8}
```
Moreover for every fixed $`0<c<C`$, radius $`R`$ and tolerance $`\epsilon>0`$, for all but $`o(T)`$ in **Lebesgue measure of heights** $`cT\le y\le CT`$, the two sets agree to tolerance $`\epsilon`$ in the radius-$`R`$ neighbourhood of $`(X(y),y)`$, measuring distances to the entire opposite set. The height estimate is uniform among paths with a common bounded initial portion, in particular from any fixed site as explained below. It is not a bound on the number of edges of paths that can spend many steps in short height intervals.

For (8), given $`\delta>0`$, mark unit columns containing any portion of a unit edge at height above $`H`$ whose upward slope is outside $`[m_--\delta,m_++\delta]`$. Only edges with unequal heights need be considered. Every unit edge is Delaunay by the strict emptiness of its closed diameter disk except for its ends. Thus by §2 for the vertical ray these stationary marks decrease almost surely to zero at each fixed column. The two-sided ergodic theorem shows that for any $`\eta>0`$ we can take $`H`$ large so the marked union $`U`$ satisfies
```math
 |U\cap[-L,L]|\le \eta L+O(1)
```
for all $`L\ge1`$, with random constants allowed. The function $`P(x)=\int_0^x \mathbf 1_{U^c}(s)\,ds`$ differs from $`x`$ by at most $`\eta|x|+O(1)`$. Above $`H`$, the composite $`P(X(y))`$ has derivative in the desired interval almost everywhere, including zero on portions in marked columns. Integrate and take $`\eta,\delta\downarrow0`$. The possible positions at height $`H`$ from a fixed starting site are bounded: otherwise finite branching gives an infinite strictly increasing path below $`H`$ by successive selection, which almost surely does not occur by §4 of the field note (the argument there applies to all contacts of $`S`$). This also gives a uniform $`O(T)`$ horizontal bound on the part under consideration.

We give the covering detail needed because exceptional nearly horizontal steps need not be uniformly steep. In a fixed rectangle as in (1) of the tail note, all triangles with $`e_U`$ or $`|\theta_U|`$ larger than a fixed positive tolerance are covered by finitely many disks with **sum of radii $`o(T)`$**. For $`e_U`$ this follows from the $`o(T)`$ mass estimate. For the angles use a fixed enlargement of the rectangle still at height comparable to $`T`$. There $`|\theta|`$ has variation $`o(T)`$ by the edge bound, and tends to zero in area fraction by the disk comparison and the tail note. Between half the angle threshold and the threshold choose a level for which the superlevel set has relative perimeter $`o(T)`$, by integrating jump lengths over the levels (equivalently the coarea bound). Its area is $`o(T^2)`$. At an interior point of each exceptional triangle increase a disk radius from a small fixed value within its interior to a small fixed multiple of $`T`$. At some radius the superlevel area occupies half the disk. By the variation Poincaré inequality in §3 for its indicator, that radius is bounded by a constant times the relative perimeter in the disk. Select a disjoint subfamily by decreasing radius. The total of the radii is $`o(T)`$ and constant enlargements cover the triangles (the initial radii are bounded below by the triangle shape bounds). This proves the assertion.

Take a small fixed angular and shape tolerance, so remaining upward unit steps have slopes of absolute value at most $`K`$, fixed in the sample. Erase from the path its traversal from first to last visit to the first covering disk met, then proceed in increasing height on what remains after the erased interval, taking the next visited disk and ending at its last visit, and so on. A disk cannot be used twice. Formally use closed disks, including a disk met at an endpoint, and skip previously used disks after the endpoint. A tangency erases only a point. Erased intervals have total height $`o(T)`$ and the sum of distances between their respective endpoints is $`o(T)`$. Connect each pair by its chord for this argument. All other steps satisfy the slope bound.

Use two dual basis vectors as in §6 with slopes $`s_i>K+1`$, possible by choosing a primitive dual vector in this open interval of slopes and adding large multiples of it to a completing vector. Its direction can be chosen by density of primitive directions. Each $`s_i y-X(y)`$ on the chord-modified path has derivative at least one except on the erased intervals. The total absolute variation on those intervals is $`o(T)`$. For any union $`V`$ of marked intercept cells for that family from §6, the height spent in $`V`$ on the unerased portions is at most
```math
 |V|+o(T)=o(T).
```
Here only $`O(T)`$ range about zero matters, and the inequality follows by integrating the derivative of $`\int_0^{s_i y-X(y)}\mathbf 1_V`$ on the entire modified path. Both sets of intercept cells may therefore be avoided except on $`o(T)`$ total height, and the two-phase test of §6 applies. This proves the claim.
