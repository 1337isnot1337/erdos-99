> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/SCALES.md) · source SHA-256 `b681fd9341741cb96996f913d3ae3d294aa523440d7fbf1a147694b545610d38`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# From side errors to direction errors on an unbounded region

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This weakens the geometric hypothesis in [VIRIAL.md](VIRIAL.md). We use the almost sure law of [TAIL.md](TAIL.md) with its completely saturated full-plane extension $`S^+`$, its Delaunay triangulation, and its limiting lattice. The argument on a disk below is a two-dimensional interior version of geometric rigidity.

## 1. Estimates

Suppose every vertex at height greater than $`h`$ has degree six in the Delaunay triangulation. For any triangle $`U`$ above $`h+12`$ let $`\alpha_U`$ be its rotation error modulo $`\pi/3`$ relative to the limiting orientation, defined by the polar part of the map to an ideal lattice triangle as in the tail note. Let $`p`$ be its barycentre and
```math
 D_j=B(p+(0,2r_j),r_j),\quad
 r_j=(5/4)^j,\quad j\ge0,\qquad D_{-1}=B(p,6).
```
Write $`e(x)=e_T`$ on triangle $`T`$, with $`e_T`$ the sum of the excesses of its three sides over one. There is an absolute $`C`$ such that
```math
 |\alpha_U| \le C\left(\|e\|_{L^2(D_{-1})}
  +\sum_{j\ge0} r_j^{-1}\|e\|_{L^2(D_j)}\right).\tag{1}
```
Choose the representative of smallest magnitude. The same conclusion holds if the degree condition is imposed only on vertices **inside** these open disks. For a single disk this is sufficient for a consistent development of its triangles, since a loop crossing the triangles in the disk contracts there. The choices on different disks need only be compared up to an ideal symmetry.

In particular the bound is $`C\sqrt\epsilon`$ if all triangles meeting the disks have $`e_T\le\epsilon\le1`$. More locally, if this bound holds on $`D_{-1}`$ and the disks $`r_j\le R`$ for $`R\ge1`$, the estimate is $`C(\sqrt\epsilon+R^{-1/2})`$, retaining the degree condition on the entire list. This includes angle errors of individual sides up to the same bound, by comparison with the polar part.

Consequently the geometric hypothesis about all high Delaunay edges in the cut criterion can be replaced by an upper bound $`\epsilon`$ on **side excess alone** above $`H-30`$, with $`\epsilon`$ sufficiently small depending on $`\eta,b`$. In this formulation use the upward types given by the nearest of the three target directions, and keep the equilibrium hypotheses. Indeed sufficiently small side excess forces degree six at the high vertices by the sum of angles, and all disks for the required high triangles stay within the region of small error. This conclusion does not require a uniform phase match or a rate of decay of side errors with height.

## 2. A linear bound from replacement

For all disks $`B(z,r)`$ in the full plane, $`r\ge1`$, simultaneously,
```math
 \sum_{T\cap B(z,r)\ne\varnothing} e_T \le C r .\tag{2}
```
For a count in a disk of radius $`s\ge 2`$, try a translate of the unit triangular lattice restricted to radius $`s-1`$. Its count can be taken at least $`\pi(s-1)^2/a`$ by averaging, with $`a=\sqrt3/2`$. The neighbours strictly within distance one of this trial set belong to the disk of radius $`s`$. Hence the old count in that disk is at least the indicated count by complete saturation.

Use all triangles meeting the disk of radius $`s`$ and distribute $`a/2`$ per triangle to the vertices in proportion to angles. Each site in the disk receives $`a`$. The triangles are contained in the disk of radius $`s+2`$ since their circumradii are below one. Thus their total area excess over $`a/2`$ is $`O(s)`$. To bound side excesses use the two equality cases in [INCREMENT.md](INCREMENT.md), §1. At the equilateral shape the excess controls the sum of side excesses by the positive first derivatives. The other case has side triple $`(1,1,\sqrt3)`$. Near it, the triangle across the long edge has area excess bounded below, by the common long edge and the Delaunay opposite-angle condition. Away from both cases use compactness and a positive minimum. A larger disk by a fixed additive constant includes all these neighbours, each counted at most three times. This proves (2).

In particular $`\int_{B(z,r)} e^2\le C\epsilon r`$ when $`e\le\epsilon`$ there, since triangle areas are bounded. We can always use an absolute constant for $`\epsilon`$. This proves the stated rate estimates from (1) by geometric series.

## 3. Rigidity inside a disk

Here is the interior estimate used for (1). For an affine-on-triangles, continuous map $`F`$ on a disk $`D`$ of radius $`r`$, there is a rotation $`R`$ such that
```math
 \|\nabla F-R\|_{L^2(\frac12 D)}
 \le C\|\operatorname{dist}(\nabla F,SO(2))\|_{L^2(D)} .\tag{3}
```
On the left use the concentric half-radius disk. Only maps of bounded gradient on each disk are needed. Rescale to radius one, identifying the plane with $`\mathbb C`$. Let $`A=F_z`$ and $`B=F_{\bar z}`$, so the differential sends $`\xi`$ to $`A\xi+B\bar\xi`$. The norm on the right controls $`\||A|-1\|_2+\|B\|_2=:\gamma`$. For $`\gamma`$ bounded away from zero use the triangle inequality. For small $`\gamma`$ extend $`B`$ by zero to the plane. There is a field $`g`$ with $`g_{\bar z}=B_z`$ in distributions and $`\|g\|_2\le\gamma`$. Indeed take the Fourier multiplier given by the ratio of the symbols of $`\partial_z,\partial_{\bar z}`$, of modulus one away from the origin, and apply Plancherel's identity.

Thus $`f=A-g`$ is holomorphic in $`D`$, using commutation of distributional derivatives. To see regularity directly, smooth the distribution locally. The smoothings are holomorphic on smaller disks and uniformly bounded on compact subsets by the mean value property and the $`L^2`$ bound. Local uniform subsequential limits agree almost everywhere with $`f`$. We have $`\||f|-1\|_2\le2\gamma`$. For all sufficiently small $`\gamma`$, $`1/2\le|f|\le2`$ on the disk of radius $`3/4`$. Otherwise a convergent subsequence on compact subsets would limit to a holomorphic function of constant modulus one, a contradiction. Take a holomorphic logarithm there. Its real part has $`L^2`$ norm at most $`4\gamma`$. Subtract from this logarithm $`i`$ times the imaginary part of its value at zero. On the radius-$`1/2`$ disk the remaining imaginary part has squared integral bounded by that of the real part. Indeed use the power series, whose nonconstant terms have equal real and imaginary squared integrals by angular orthogonality, and whose constant is real. Exponentiating gives $`\|f-\zeta\|_2\le C\gamma`$ on that disk for a constant $`\zeta`$ of modulus one. The derivative of the exponential on the relevant segments is bounded by two. Returning to $`A,B`$ proves (3).

## 4. The comparison at successive scales

On each disk choose a continuous map to unit equilateral triangles, preserving orientation on every face and agreeing across each shared side inside the disk. Existence follows from the degree condition by continuation. In detail a path avoiding the vertices continues the image across each crossed side uniquely. Going around a vertex gives the identity since six triangles fill the six sectors. Polygonal loops inside the disk with the interior vertices removed are generated by these circuits, including transport to them and back. Thus the map is well defined and extends at vertices. Two such maps differ on a connected overlap by a translation and rotation through a multiple of $`\pi/3`$ if their initial images lie in the same reference triangular lattice.

The distance of each triangle derivative to $`SO(2)`$ is at most $`Ce_T`$, by the sine rule shape bounds and the two-vector Gram matrix test, or directly by compactness away from the equilateral shape. Apply (3) on each disk. The half-disks for successive radii $`r,5r/4`$ overlap on a disk of radius at least $`r/4`$, since the centres are $`r/2`$ apart and the smaller radius is $`r/2`$. The first half-disk at radius one is inside the half-disk at index $`-1`$. Compare the approximating rotations on these overlaps, modulo $`\pi/3`$, by the triangle inequality. Their angular difference is at most $`C`$ times the sum of the two norms on the right of (1), with the indicated radius factors. For the initial comparison use that $`U`$ is wholly inside the initial half-disk and has area bounded below, so the estimate also controls its polar rotation.

The rotations on the large disks converge to the limiting rotation modulo $`\pi/3`$. Indeed their half-disks are contained in regions $`|x|\le C' r_j`$, $`c' r_j\le y\le C' r_j`$ with fixed positive $`c',C'`$ for all large $`j`$. The area fraction with large angular error there tends to zero by the tail note. On the half-disk itself the mean squared approximation error in (3) is $`O(1/r_j)`$ by (2). These facts identify the limiting rotation. The almost sure high-box statements suffice simultaneously for every initial location since it is fixed in taking the limit, and one can use rational enlarged boxes. Summing the angular differences proves (1).
