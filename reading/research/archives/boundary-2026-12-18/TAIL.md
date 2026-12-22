> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/TAIL.md) · source SHA-256 `93d02a7069e50baf6008b7193a7e444bf08d574c79f5437a6131b70750a3dbee`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# The lattice at infinity in a typical flat limit

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Consider the law of the unscaled limit $`S`$ at a uniform boundary vertex of minimizing unit polygons, as in [SATURATION.md](SATURATION.md). We use the increment estimates, orientation lemma and flux fields of [INCREMENT.md](INCREMENT.md). Here $`a=\sqrt3/2`$ and $`\Lambda=\mathbb Z(1,0)+\mathbb Z(1/2,a)`$. The $`x`$-axis runs along the wall, $`y`$ points inwards.

**Proposition.** Almost surely there is a single triangular lattice $`\mathcal L`$ of unit separation, with both orientation and translation fixed, such that for every $`0<c<C<\infty`$ the following holds. For $`T\to\infty`$ and any fixed $`\epsilon>0`$, in
```math
 |x|\le CT,\qquad cT\le y\le CT \tag{1}
```
only $`o(T^2)`$ points of $`S`$ have distance more than $`\epsilon`$ from $`\mathcal L`$, and only $`o(T^2)`$ lattice positions there have distance more than $`\epsilon`$ from $`S`$. In particular this is a single reference lattice for all sufficiently remote strips in this sense. The conclusion is about area fractions. It gives no uniform bound for individual exceptional points.

The lattice is unique and changes by the same translation when the root changes by an integer. Its orientation is thus invariant, as is the height of a horizontal lattice row modulo the spacing of the rows, when there are such rows. The proof first gets rotations to accuracy $`o(1/T)`$ over (1). To fix the translation it uses a vertical flux comparison over rectangles much wider than their height.

## 1. Finite mean error above a unit of wall

Use the full-plane extension $`S^+`$ of the saturation note. Every point of the plane has distance strictly less than one from some site, by the single insertion test. Triangulate by Delaunay triangles, resolving ties by a fan at the lexicographically first vertex of each cocircular face. This choice is measurable and invariant under translation, since the covering and separation give locally bounded lists for testing the circles. No triangle crosses the wall, whose edges have empty closed diameter disks except for their ends. All triangles have circumradius less than one, diameter at most two and area at least $`a/2`$. Below the wall all triangles are perfect.

Let $`E_U=|U|-a/2`$ for a triangle $`U`$, and $`e_U`$ the sum of its three side excesses over 1. Put these masses at its barycentre. Then
```math
 \mathbb E\sum_{0\le x_U<1} (E_U+e_U)<\infty. \tag{2}
```

Indeed for each $`H>0`$,
```math
 \mathbb E\,\#\{z\in S:0\le x_z<1,\ 0\le y_z<H\}\ \ge H/a .
```
For $`h<H`$ use (8) in the increment note. Points at depth less than $`h`$ have total number at least $`(h/a-o(1))k`$, with $`k\sim\pi D`$ the wall count. Average in the local frame with horizontal weight $`(1-|x|)_+`$ and continuous vertical cutoff one on $`[0,h]`$, zero at and above $`H`$, between zero and one. Each such point contributes $`1+o(1)`$ before dividing by $`k`$, since the nearby wall is uniformly a straight unit chain up to $`o(1)`$ and the horizontal weights form a partition of unity. Use a compactly supported continuous extension below zero. Pass to the limit and use stationarity by integer shifts to replace the horizontal weight by the unit interval, then let $`h\uparrow H`$.

In the region $`0\le y\le H+2`$ use all triangles contained there. Their mean total area per unit length is at most $`H+2`$. For each triangle distribute $`a/2`$ to its vertices in proportion to its angles. Every vertex counted in $`0<y<H`$ receives $`a`$, and wall vertices receive $`a/2`$. These mean comparisons are exact by integer stationarity. For instance, sum on intervals of length $`L`$ and divide by $`L`$, letting $`L`$ tend to infinity for fixed $`H`$. The end error is $`O_H(1)/L`$. Thus the expected total of $`E_U`$ on the indicated triangles per unit length is at most $`2+a/2`$. Increase $`H`$ and use monotone convergence. The estimate for $`e_U`$ follows by the two equality cases and opposite-neighbour argument of §1 of the increment note. Each neighbour is used at most three times, at horizontal distance at most four. This proves (2).

## 2. Rotations on overlapping large disks

For $`T=2^j`$ the sum of $`e_U`$ over triangles meeting (1) is almost surely $`o(T)`$. Indeed the expectations of these sums divided by $`T`$ are summable by integer stationarity, (2), and bounded overlap of the height bands enlarged by two. Use this also on any fixed enlargement staying above $`c'T`$ with $`c'>0`$, and take the common full-measure set for rational choices.

Cover (1) by a fixed finite connected mesh of disks of radius $`\lambda T`$, with fixed $`\lambda>0`$ sufficiently small in terms of $`c`$, and centres free to move by up to $`\lambda T/20`$. For instance use grid spacing $`\lambda T/4`$ and centres within that spacing of the rectangle or inside. Choose each centre so that (3) of the increment note holds with $`\delta=o(1)`$. Here $`\mu`$ in that condition is the sum of $`e_U`$ over triangles meeting the disk. All enlarged disks lie in a fixed larger rectangle of total mass $`m_T=o(T)`$. Projecting that mass onto the $`x`$-axis, failure at a radius $`l\ge1`$ requires mass $`>\delta l`$ within projected radius $`l+3`$. The one-dimensional maximal inequality bounds the bad abscissas by $`O(m_T/\delta)`$. One can take $`\delta=\sqrt{(m_T+1)/T}`$. The mesh still covers the rectangle, with adjacent overlaps containing disks of radius bounded below by a fixed multiple of $`T`$.

For clarity, the disk lemma used here is local. Its proof requires the triangles meeting each disk and their local Delaunay, separation and radius bounds, so applies to this infinite triangulation. The maximizing rotations $`B`$ map physical directions to reference directions. The six phases in §2 there have average moduli $`1-o(1)`$ on each disk as $`\delta\to0`$. Two overlapping rotations then differ by $`o(1/T)`$ modulo $`\pi/3`$. In fact the comparison in that proof gives an exponential of frequency $`(B_1-B_2)^t k`$ whose average modulus on a disk of radius comparable to $`T`$ tends to one. After rescaling, the average modulus is strictly below one at each nonzero frequency, continuous, and tends to zero at infinity. This proves the improved comparison.

Use the mesh first for $`|x|\le 2T`$, $`T\le y\le 4T`$. Meshes at $`T`$ and $`2T`$ have comparable radii and large overlaps, so a chosen rotation $`B_T`$ differs from $`B_{2T}`$ by $`o(1/T)`$ modulo $`\pi/3`$. Summing the geometric series gives an orientation $`B_\infty`$ with
```math
 \operatorname{dist}_{\bmod\,\pi/3}(B_T,B_\infty)=o(1/T).
```
Pass to any other rectangle (1) by using a larger connected mesh with both inside. Comparison also works for any two fixed radius ratios and any overlap on the scale $`T`$, by the same exponential argument. No choice of mesh affects the limit. Changing the root by any fixed integer preserves the orientation by comparison on overlaps. The limit is measurable, for instance by taking the limiting sixth power of the local polar rotations averaged over the first rectangles. These sixth powers concentrate by the variation bound $`O(m_T/T)`$ on each rescaled disk in §2 of the increment note. Their limiting rotation agrees with the maximizing one by that proof (the phase averages tend to one). Choose its representative $`B_\infty`$ by an angle in $`[0,\pi/3)`$.

For a dual vector $`k\in\Lambda^*`$ write $`\psi_k,V_k`$ for the phase and field in §2 of the increment note, now with trial rotation $`B_\infty`$ everywhere. Set $`v=B_\infty^t k`$. On each rectangle (1) there are constants $`|c_{k,T}|=1`$ such that
```math
 \dashint_{(1)}|\psi_k-c_{k,T}|+|V_k-2v c_{k,T}|=o(1). \tag{3}
```
The average here applies to the sum of both terms. Indeed on each disk choose the maximizing branch near $`B_\infty`$. Changing it to $`B_\infty`$ changes the exponent by $`o(1)`$ uniformly on the rectangle and its disks, since $`|z|=O(T)`$. Away from a set of relative area tending to zero the cutoff tends to one and $`A_U`$ tends to $`B_\infty`$ in the chosen branches. The six shortest dual vectors give the unit phase constants by their average moduli. Two form an integer basis of the dual lattice. Multiplication and conjugation of uncut phases give the claim for every other fixed $`k`$. The constants agree to $`o(1)`$ on overlapping disks, hence on all fixed rectangles at that scale, by taking a larger rectangle as above. Take $`c_{k,T}`$ to be the normalized mean over the first rectangle whenever the mean is nonzero.

## 3. The vertical flux fixes the translation

Suppose first $`v_y\ne0`$. For a fixed positive integer $`h`$ the horizontal averages of $`(V_k)_y`$ over $`[-L,L]\times[h,h+1]`$ have an almost sure limit $`b_{k,h}`$ as integers $`L`$ tend to infinity. To see the possible twist from the exponential, put $`\tau S=S-(1,0)`$. By the choice of branches, integer stationarity and invariance of $`B_\infty`$,
```math
 V_k(S,(x+j,y))=e^{2\pi i j v_x}\,V_k(\tau^j S,(x,y)).
```
Apply the two-sided pointwise ergodic theorem on the product of the rooted law with a uniform circle variable $`\zeta`$, to $`(S,\zeta)\mapsto(\tau S,\zeta e^{2\pi i v_x})`$ and the observable $`\zeta\int_{[0,1]\times[h,h+1]}(V_k)_y`$. This transformation preserves the product measure. The conclusion holds also with $`\zeta=1`$ by the common multiplicative factor. In the same way without a twist, the average of the $`e_U`$ mass in these horizontal columns at all heights $`y\ge h-4`$ converges to $`m_h`$, its conditional expectation given the invariant sets. We have $`m_h\to0`$ almost surely by (2). These statements hold simultaneously for the countable choices of $`k,h`$.

Take $`L=NT`$ with fixed integer $`N\ge2`$. Compare the bottom average just used with the average over $`[-L,L]\times[T,2T]`$. Inequality (4) of the increment note, the divergence estimate, bounds the difference by
```math
 C_k\,\frac{\sum_{|x_U|\le L+4,\ y_U\ge h-4}e_U}{2L}
      + O_k(T/L).
```
Indeed integrate the divergence between one level in each of the two height intervals and bound the two vertical sides by the field bound. Average the levels. The calculation may be done by integration on each triangle, including jump terms across edges, with side endpoints perturbed outwards by at most a unit to avoid coincident edges. Such perturbation changes the averages by $`O_k(1/L)`$. No error on the wide upper strip needs to be summed over heights.

By (3) the second average is $`2v_y c_{k,T}+o(1)`$. Thus
```math
 \limsup_{T=2^j\to\infty}|2v_y c_{k,T}-b_{k,h}|
 \le C_k(m_h+1/N).
```
First let $`N`$ increase through integers. Then send $`h`$ to infinity. The sequence $`c_{k,T}`$ is Cauchy because $`v_y\ne0`$. If $`v_y=0`$ and $`k\ne0`$, express $`k`$ as a sum of two dual vectors whose physical vertical components are nonzero. The product rule in (3) gives convergence also in this case. For zero use constant one.

The limits $`c_k`$ therefore form a character of the dual lattice. There is a unique $`u`$ modulo $`\Lambda`$ with $`c_k=e^{2\pi i k\cdot u}`$ for all $`k`$, by taking the two basis phases. Put
```math
 \mathcal L=B_\infty^{-1}(u+\Lambda).
```
The sign follows from the expression $`B_\infty z-F_U(z)`$ in the phase. The transformation under a change of root follows from the same exponential and uniqueness, or from the geometric description below.

## 4. Matching local positions

On all but a relative $`o(1)`$ area of (1) the triangle derivative differs by $`o(1)`$ from $`B_\infty`$ and the phase values for two basis indices differ by $`o(1)`$ from $`c_k`$, choosing errors tending to zero sufficiently slowly in (3). For any triangle containing such a point, all its vertices have distance $`o(1)`$ from $`\mathcal L`$. Indeed the phase at the point gives $`B_\infty z-F_U(z)=u+o(1)`$ modulo $`\Lambda`$. The derivative comparison extends this over the triangle of diameter at most two, and $`F_U`$ maps vertices to lattice points. The number of other triangles meeting (1) is $`o(T^2)`$ by their minimum area, using a slightly larger rectangle. Thus all but $`o(T^2)`$ sites there match lattice points, injectively by separation.

Conversely a lattice point belongs to a triangle, and if that triangle is good, one of its vertices is $`o(1)`$ away. Under the reference map its vertices are within $`o(1)`$ of the vertices of a unit lattice face after the common translation, with no other lattice point in or arbitrarily near that face. Each bad triangle can account for only boundedly many exceptions. This proves both assertions along dyadic $`T`$, hence for all $`T`$ by enlarging $`C`$ and decreasing $`c`$.

Finally, if another lattice obeyed the same assertions, take ever larger fixed disks in the interior of the rectangles which avoid all exceptions for both and have errors tending to zero. Such disks exist by the negligible exceptional counts for each fixed error and radius. Translate each disk centre by a nearby vector of $`\mathcal L`$ to a bounded location, taking $`\mathcal L`$ to be based at one of its points for this argument. Passing to a subsequence gives equality of the two lattice orientations from the agreements on expanding disks. With the orientations equal, distinct translates have a fixed positive separation, impossible. This also proves uniqueness.
