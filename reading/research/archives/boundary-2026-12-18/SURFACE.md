> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/SURFACE.md) · source SHA-256 `147810e7fdf0d6779cf0a46508e0e43e699e7eeba1059b0f39997ca515d78116`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Surface count and replacement at a flat wall

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This note concerns the law of a typical flat limit of globally minimizing unit polygons. It uses the lattice $`\mathcal L`$ at infinity proved in [TAIL.md](TAIL.md). We work throughout in the fixed units of the planar packing and set $`a=\sqrt3/2`$.

## 1. The surface count

For any packing $`A`$ above $`y=0`$ including the boundary if desired, define
```math
 \sigma_{N,T}(A)=\frac{1}{2L T}\int_T^{2T}
 \#\{(x,y)\in A: |x|< L,\ y<t\}\,dt-\frac{3T}{2a},
 \qquad L=NT.
```
Here $`N`$ runs through positive integers and $`T`$ through powers of two. A number $`s`$ is a lower bound for the surface count if
$`\liminf_{N\to\infty}\liminf_{T\to\infty}\sigma_{N,T}(A)\ge s`$.

For the random packing $`S`$ let $`\mathscr I`$ be the invariant sets for horizontal integer translation. With the Delaunay triangulation of the tail note define
```math
 d=\frac1a\mathbb E\left[\sum_{0\le x_U<1} E_U\ \middle|\ \mathscr I\right],\qquad
 E_U=|U|-a/2,\qquad \sigma=\tfrac12-d .
```
The abscissa $`x_U`$ is that of the barycentre. Let $`A_m=S_m+(0,ma)`$ for each integer $`m\ge0`$, where $`S_m`$ is the packing extended by $`m`$ triangular rows as in [SATURATION.md](SATURATION.md). Almost surely, for every such $`m`$,
```math
 \sigma_{N,T}(A_m)=\sigma+O(1/N)+o_{N,m}(1). \tag{1}
```
Here the $`O(1/N)`$ has an absolute constant. Each $`A_m`$ has the lattice $`\mathcal L+(0,ma)`$ at infinity in the sense of (1) of the tail note.

To prove (1), take the piecewise linear vertical weight $`w`$ equal to one up to height $`T`$, zero from $`2T`$ onward and linear in between. In the upper half-plane of $`A_m`$ distribute $`a/2`$ of area per Delaunay triangle $`U`$ to its three vertices in proportion to their angles, leaving excess $`E_U`$ at the barycentre. These triangles are the original ones translated and the perfect triangles in the added rows. Each interior vertex receives $`a`$, and each boundary vertex $`a/2`$.

Compare the weighted integral of area with the weighted charges. For a triangle away from the two kinks, the error is at most $`C e_U/T`$, where $`e_U`$ is its sum of side excesses. Indeed the barycentre integrates affine functions exactly, each angle differs from $`\pi/3`$ by at most $`C e_U`$ by the cosine rule, and the vertex weights differ by at most $`2/T`$. On the two bands of width four around the kinks, use $`O(1/T)`$ per triangle. The two vertical ends cost $`O(T)`$ by packing. After dividing by $`2L`$, the first two errors are $`o(1)`$ by (2) of the tail note and the pointwise ergodic theorem. The end cost is $`O(1/N)`$. The excess term divided by $`2L`$ converges to $`ad`$. This follows by applying the ergodic theorem to the total column mass and its tails beyond each fixed height and using integrability. Thus the weighted area per unit length $`3T/2`$ equals
```math
 a(\sigma_{N,T}(A_m)+3T/(2a)-1/2)+ad+O(1/N)+o(1).
```
This proves (1).

If $`d=0`$, $`S`$ is almost surely the exact triangular lattice above the wall on this event. Indeed the nonnegative masses vanish in every unit column by conditional expectation and countability. The circumradii are strictly less than one, so equality forces all triangles to be unit equilateral. They propagate from the wall edges.

## 2. Comparing two packings

**Theorem.** Almost surely, simultaneously for all integers $`m\ge0`$, the following assertion holds. Suppose a unit-separated packing $`B`$ in $`y\ge0`$ has a lattice $`\mathcal L_B`$ at infinity as in (1) of the tail note, and $`s`$ is a lower bound for its surface count. Suppose $`\mathcal L_B`$ can be brought arbitrarily close to $`\mathcal L+(0,ma)`$ by horizontal translations. Precisely, these are translates of the same oriented unit triangular lattice, and for every $`\eta>0`$ some horizontal translate of $`\mathcal L_B`$ equals $`\mathcal L+(0,ma)+u`$ for $`|u|<\eta`$. Then
```math
 \sigma\ \ge s. \tag{2}
```
The quantifier over $`B`$ is inside the almost sure assertion. No stationarity of $`B`$ is needed.

**Step 1. Restrictions on finite gains.** Fix $`m`$ and a rational $`g>0`$. For an integer $`L>10m+10`$ and $`0<\epsilon<1/10`$ consider the event that $`A_m`$ admits a finite replacement gaining at least $`g L`$ points with all changed positions in $`[-2L,2L]^2`$. Insertions must have height at least $`-\epsilon`$ and all distances must be at least one. Call this event $`E(L,\epsilon)`$. It is measurable by the compact witness argument of the saturation note, using a slightly enlarged box if needed to mark sites. A bound for each deletion and insertion count follows from separation.

There is an absolute $`C`$ for which
```math
 \mathbb P(E(L,\epsilon))\ \le C\epsilon/g . \tag{3}
```
To see this, let the probability be $`\alpha>0`$. Regard the same changes as replacements in $`S_m`$ with insertions at heights $`\ge-ma-\epsilon`$. The transfer in the saturation note applies to this box for fixed $`L,m,\epsilon`$. Indeed the additional downward allowance only changes the outer radius. The projection and separating levels there may be taken with a still smaller parameter. Restrict first to a subset of probability at least $`\alpha/2`$ for which the finite strictness argument applies uniformly, then take the projection parameter sufficiently small to make the total displacement less than $`\epsilon/2`$ and all affected lower bounds strict. The pre-displacement outer radius relative to the actual hull is at most $`ma+\epsilon+o(1)`$. Thus the final diameter is at most $`D+2(ma+2\epsilon)`$. As there, a finite open cover of a set of probability at least $`\alpha/4`$ gives at least $`\alpha k/8`$ acceptable roots eventually.

A greedy selection separated by $`30L`$ uses at least $`\alpha k/(C_1 L)`$ roots for an absolute constant $`C_1`$. Indeed for each fixed $`L`$ the local flat limit of the wall gives at most $`100L`$ vertices within $`30L`$ of any vertex for all sufficiently large polygons, uniformly in the vertex. One can also use the uniform polar arclength comparison for nearby boundary positions. The changed patches do not interact and we obtain at least $`|A_D|+(m+\alpha g/C_1)k`$ points. Capacity inequality (1) of the saturation note gives $`\alpha g/C_1\le 2\epsilon/a`$, proving (3).

**Step 2. Splicing at a high level.** Fix a sample for which (1) and the tail proposition hold. Suppose $`s>\sigma`$ and fix a rational $`0<g<(s-\sigma)/4`$. Translate $`B`$ horizontally so the lattice mismatch vector has norm less than $`\theta=\epsilon^3/1000`$. For the fixed $`\epsilon`$ this translation is fixed. It preserves the tail property with the same change in the lattice, and the lower bound $`s`$ on the surface count. For the latter statement, the count difference at the two vertical ends for a horizontal shift $`w`$ is $`O((|w|+1)T)`$, which after division by $`2L`$ is $`O((|w|+1)/N)`$.

For $`T\le t\le 2T`$, remove the sites of $`A_m`$ with $`|x|<L,\ y<t`$, and use the sites of the translated $`B`$ with $`|x|<L-3,\ y<t`$, lowering all of them by $`\epsilon`$. Loss at the two ends is $`O(T)`$ sites. We check the average loss needed to avoid conflicts at the top seam.

In the strip $`T-4\le y\le 2T+4`$, $`|x|\le L+4`$, all but $`o(T^2)`$ sites in each packing are within $`2\theta`$ of a site of the same lattice, by the tail property. The matched lattice sites are distinct within each packing. The two error thresholds may in fact be taken to tend to zero with $`T`$, relative to each packing's own lattice. The fixed translation mismatch between the two reference lattices has norm at most $`\theta`$.

Only pairs with original heights within two of $`t`$ need checking. Omit candidates from $`B`$ in that band that are exceptional or within distance two of an exceptional retained site. By bounded local counts and integration in $`t`$ this costs $`o(T^2)/T=o(T)`$ on average. If a candidate and retained site are matched to distinct lattice sites, their squared distance before lowering is at least $`(1-4\theta)^2`$ and gains at least $`\epsilon^2`$ by lowering. If matched to the same one, discard the candidate. Such a pair is on opposite sides of the cut for a set of levels of length at most $`4\theta`$. Consequently the average loss from the last rule is at most $`C_2\theta L`$ for an absolute constant $`C_2`$. Thus the total average seam cost is
```math
 C_2\theta L+o_{N,\epsilon}(L)
```
as an upper bound. When the lattice phase is matched exactly the $`C_2\theta L`$ term can be omitted by letting the matching error tend to zero.

Combining the average counts, the gain divided by $`2L`$ is at least
```math
 s-\sigma-C_2\theta-O(1/N)-o(1)
```
in the iterated lower limit in $`T`$ and $`N`$, where horizontal translation can affect the constant of $`1/N`$. Hence for every sufficiently small fixed $`\epsilon>0`$, all sufficiently large integers $`N`$ and then all sufficiently large dyadic $`T`$ there is a level giving $`E(NT,\epsilon)`$. The replacement is confined to the stated box, including the changed sites of height zero.

**Step 3. The order of quantifiers.** For each fixed $`m,g`$ every sample allowing such a $`B`$ is contained, apart from the common null set already excluded, in
```math
 \liminf_{j\to\infty}\ \liminf_{N\to\infty}\ \liminf_{T=2^l\to\infty}
 E(NT,1/j).
```
This measurable set has probability zero by (3) and Fatou's inequality on indicators. A countable union over $`m,g`$ proves (2).

## 3. Consequences for orientations and phases

For any lattice $`\mathcal M`$ of unit triangular type let $`P(\mathcal M)`$ be the closure of its set of heights, either $`\mathbb R`$ or $`\gamma+b\mathbb Z`$ with $`0\le\gamma<b`$. In the latter case there is a primitive horizontal lattice vector of length $`\ell=a/b`$. Indeed for a lattice basis the two vertical projections generate a discrete group precisely when there is such a vector. The fundamental area gives the formula for $`b`$. Necessarily $`\ell\ge1`$ and $`\ell^2=i^2+ij+j^2`$ for integers $`i,j`$. Two lattices of the same orientation meet the comparison condition exactly when their closed sets of heights agree. This follows by aligning the horizontal coordinates of two sites with arbitrarily close heights.

For the clipped lattice $`B=\mathcal M\cap\{y\ge0\}`$ the surface count is
```math
 s(\mathcal M)=\begin{cases}
 0 &\text{if }P(\mathcal M)=\mathbb R,\\
 (1/2-\gamma/b)/\ell &\text{otherwise}.
 \end{cases} \tag{4}
```
In the row case count one site per length $`\ell`$ with bounded end error, sum up to $`t`$ and average the fractional part of $`(t-\gamma)/b`$ over $`T\le t\le2T`$. The end errors after normalization are $`O_{\mathcal M}(1/N)`$. In the dense case tile by the centred lattice Voronoi hexagons. Integrating $`w(y)`$ over cells gives the exact centre rule times $`a`$ away from the two kinks, except for the bottom cut. Kink and end errors after normalization are $`o(1)+O(1/N)`$ as in (1). Along the bottom, integrate over $`x`$ the difference between the length above the cut measured in whole cells whose centres have $`y\ge0`$ and the length above the cut in the half-plane. This difference is confined to $`|y|\le2`$. It is a bounded Riemann-integrable function of the lattice translate on its torus, since in a fixed bounded window there are only finitely many polygonal changes and possible ties on sets of measure zero. Its average over all translates is zero by central symmetry across the origin, which reverses the difference away from boundary ties. The horizontal average tends to this mean. Indeed each nonconstant dual exponential has nonzero horizontal frequency because the projected heights are dense. Integrate these exponentials and approximate continuous functions by trigonometric polynomials, then bound the Riemann-integrable function above and below by continuous functions with arbitrarily close means. This proves (4).

Applying (2) to (4) for every $`m`$ gives the following conclusions on the same probability-one event.

* In the dense case $`\sigma\ge0`$ and $`d\le1/2`$.
* In the row case with $`\ell`$ irrational, $`\sigma\ge1/(2\ell)`$. The extra $`m`$ rows add $`m\ell`$ to the height phase in units of $`b`$, dense modulo one. Take a sequence with the new phase tending to zero from above.
* For integer $`\ell`$, $`\sigma\ge (1/2-\gamma/b)/\ell`$.
* In particular if $`\ell=1`$ and the height phase is zero, then $`d=0`$ and the whole limiting packing is the triangular lattice above the given wall. An arbitrary horizontal shift of that lattice at infinity is ruled out in this case by the conclusion at zero defect.

More generally take two samples on the probability-one event with the same limiting orientation. For dense projected heights, (2) in both directions with $`m=0`$ gives identical $`\sigma`$. For discrete projected heights and phases $`\gamma_1,\gamma_2`$, let $`\Delta`$ be the representative of $`\gamma_1+ma-\gamma_2`$ modulo $`b`$ in $`[0,b)`$. Translate the second packing up by $`\Delta`$ before using it as $`B`$. This reduces the surface count by $`\Delta/a`$. To verify this last assertion one can apply the weighted charge calculation of (1) above the new bottom, losing a strip of area $`\Delta`$ per unit length. Thus
```math
 \sigma_1\ge \sigma_2-\Delta/a. \tag{5}
```
If $`\ell`$ is irrational both samples again have the same $`\sigma`$, by first approximating $`\Delta=0`$ and then reversing the comparison. For integer $`\ell`$ the function $`\sigma+\gamma/a`$ is nondecreasing in $`\gamma`$ among observed samples with the same orientation, and its total variation on $`[0,b)`$ is at most $`b/a`$. The second bound follows by applying (5) in the reverse order. The function can have jumps.

These statements do not force the orientation at infinity to have horizontal rows, or force the phase of such rows to vanish.
