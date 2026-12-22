> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/FAN.md) · source SHA-256 `d6a7697742df2e65d281f8ada2d982a21fd87b9725e4835d15b3cf8336f28346`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Forces far above a marked vertex

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This treats typical flat limits with a tilted lattice at infinity. There is **no** assumption here of eventual exact agreement with the lattice, a uniform bound on site errors, or a prescribed rate of approximation. We use a bounded loading, for example one of those in §6 of [PRESSURE.md](PRESSURE.md). The angular estimate is related to https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/ray-stress.md. We identify the entire limiting distribution of one loading, including its weights, and obtain an identity at every transverse line.

## 1. Statement

Let $`S`$ be a typical flat limit as in [TAIL.md](TAIL.md) with wall $`W`$ at $`y=0`$. The ideal triangular lattice at infinity has no horizontal unit vector. First suppose the wall is the only full horizontal unit row. Give nonnegative weights $`\lambda_e`$ to contacts (length one) other than wall edges. Assume
```math
 F_p=\sum_{q}\lambda_{pq}(q-p)=0\quad(p\notin W),\qquad
 \sum_{p\in W}|F_p|<\infty .
```
Assume also the following uniform cut bound, which holds for the loadings from finite polygons with bounded total reactions and vanishing gap cost. For each unit vector $`n`$ and each $`b`$,
```math
 \sum_{e\ {\rm crossing}\ n\cdot x=b}\lambda_e |n\cdot d_e|\le C .\tag{1}
```
Here $`d_e`$ is either orientation of the edge vector, and it suffices to take lines not passing through sites. Indeed §6 of the pressure note gives the same estimate on every finite sublist of crossings, by equilibrium on a half-plane before the limit. These hypotheses allow infinite support and do not require joint stationarity of the loading with $`S`$.

Write $`d_1,d_2,d_3`$ for the three upward unit directions of the limiting lattice. Define a positive semidefinite matrix-valued measure $`P`$ along the edges by
```math
 P=\sum_e\lambda_e\, d_e d_e^{\mathsf T}\, \mathcal H^1|_e .
```
Then there are unique numbers $`a_1,a_2,a_3\ge0`$ such that for every continuous compactly supported scalar test function $`\phi`$,
```math
 \boxed{\quad
 \lim_{R\to\infty}\frac1R\int\phi(x/R)\,dP(x)
 =\sum_{l=1}^3 a_l\,d_ld_l^{\mathsf T}\int_0^\infty \phi(t d_l)\,dt .\quad} \tag{2}
```
One or two weights may vanish. We have
```math
 \sum_{l=1}^3 a_l d_l=\sum_{p\in W} F_p,\qquad
 \sum_{e\ {\rm crossing}\ n\cdot x=b}\lambda_e|n\cdot d_e|
 =\sum_{l=1}^3 a_l(n\cdot d_l)_+ -\sum_{p\in W:\ n\cdot p>b} n\cdot F_p . \tag{3}
```
For the second formula take lines avoiding sites. Both statements hold simultaneously for all such loadings, almost surely on the indicated event.

If other full rows occur, cut the graph at the **highest** full horizontal unit row, retain the portion above and omit the edges along this new wall. The same results hold with its sites used instead of $`W`$. Indeed the top row exists as there are no horizontal unit edges at arbitrarily large heights in a fixed column by [RAYS.md](RAYS.md). Distinct full rows have separation at least $`a`$, as do other sites from such a row. No contact jumps over it. The upward forces there have finite total by (1) on a slightly higher line and the projection bound $`a`$. The row height and horizontal phase are invariant data, so the stationarity arguments apply unchanged in coordinates about this row. A positive load at the old wall reaches the new wall by a strictly ascending path of positive loads, using equilibrium and §4 of the field note.

## 2. The radial limit

Use the trace $`m=\operatorname{tr}P`$, the scalar length measure with weights $`\lambda`$. By integrating (1) in the two coordinate directions and adding, we have $`m(B(z,r))\le 4Cr`$. Indeed each edge contributes the sum of the squares of its two coordinate projections per unit length inside the ball. For a smooth compactly supported vector field $`V`$ the sign convention is
```math
 \int DV:dP=-\sum_{p\in W}V(p)\cdot F_p, \tag{4}
```
by integrating on individual segments. At $`x\ne0`$ write $`\hat x=x/|x|`$. Testing (4) on the radial unit vector cut off inside radius one and beyond radius $`R`$ gives
```math
 \int_{|x|>2}\frac{(I-\hat x\hat x^{\mathsf T}):dP(x)}{|x|}<\infty. \tag{5}
```
Indeed use cutoffs equal to one from $`2`$ to $`R`$ and zero past $`2R`$, with bounded derivatives on the inner annulus and derivatives $`O(1/R)`$ on the outer one. Their derivative terms are bounded by the ball estimate, and the integrand is nonnegative. The boundary term is bounded by the total reactions.

The measures on the left of (2) have weakly convergent subsequences against compactly supported continuous tests by the same ball estimate. Each limit $`Q`$ has no atom at zero. By (5) it is $`\hat x\hat x^{\mathsf T}\,d\mu`$ away from zero for a positive scalar measure $`\mu`$. Indeed the integral on any annulus bounded away from zero in the rescaled variables tends to zero in (5), and the only positive matrices with zero transverse part are radial. By (4) the limit has zero divergence away from zero. In polar coordinates use tests $`V(x)=g(\hat x) f(|x|)\hat x`$ with $`f`$ supported off zero. Thus $`\int g f'\,d\mu=0`$. The distributional derivative in the radial variable vanishes, so $`d\mu=dt\,d\nu(\omega)`$ for a finite positive measure on the upper semicircle, endpoints included. Equivalently, compare radial tests of equal integral using their compactly supported antiderivative of the difference.

In fact this angular measure is unique. For a smooth $`2\pi`$-periodic function $`g`$ use the scalar function $`L(x)=|x|g(\arg x)`$ off zero. Its gradient is bounded with $`\nabla L\cdot\hat x=g`$, and
```math
 D^2L=\frac{g+g''}{|x|}(I-\hat x\hat x^{\mathsf T}).
```
Use (4) with $`V=\xi(|x|)\chi(|x|/R)\nabla L`$, where $`\xi`$ cuts away $`|x|\le1`$ as before and $`\chi`$ equals one up to one and zero from two onward. The reaction sum converges absolutely, as do the terms with derivative of $`\xi`$ or with $`D^2 L`$ by (5). On a subsequence the term with derivative of $`\chi`$ tends to
```math
 \int_1^2\chi'(t)\,dt\int g(\omega)\,d\nu(\omega)=-\int g\,d\nu.
```
Hence the last integral is determined for every such $`g`$, proving uniqueness and convergence along the full sequence.


## 3. Identifying the directions at positive heights

On every rectangle $`|x|\le C_0 R`$, $`c_0R\le y\le C_0R`$, $`0<c_0<C_0<\infty`$, the sum of the Delaunay side errors $`e_U`$ in a fixed proportional enlargement still bounded away from the wall is $`o(R)`$, by the ergodic tail estimate of §1 of the tail note. We claim that outside balls of total radius $`o(R)`$, all contact edges in the rectangle approach the limiting orientation modulo $`\pi/3`$ uniformly.

Here are details of the use of the disk estimate. Let $`E_R=o(R)`$ be the mass of side errors counted by triangle barycentres in the enlargement. Choose $`\epsilon_R\to0`$ with $`E_R/\epsilon_R=o(R)`$. Mark centres where some disk of radius $`1\le r\le cR`$ contains more than $`\epsilon_R r`$ mass, using a sufficiently small fixed $`c>0`$. A disjoint selection enlarged fivefold covers the marked centres and has sum of radii after enlargement at most $`5E_R/\epsilon_R`$. Constants can be increased to count triangles meeting a disk instead, since triangle diameters are bounded. At every remaining centre the orientation lemma of §2 of [INCREMENT.md](INCREMENT.md) applies on a disk of radius comparable with $`R`$, and its assigned rotation agrees with the mesh of §2 of the tail note up to $`O(1/R)`$ by overlap. Compare on successively halved disks to a radius $`l\to\infty`$ with $`\epsilon_R l=o(1)`$. The sum of the rotation errors is $`O(1/l)`$ and the total error on the last disk tends to zero. Its individual triangles therefore approach the limiting orientation. The contact edges are Delaunay edges by emptiness of their closed diameter disks away from the two endpoints. This proves the claim, including when we mark the midpoint and charge the entire edge by increasing the radii by one.

The $`m`$ mass of the covering balls is $`o(R)`$ by the ball estimate, independently of the choice of loading. On their complement all directions are close to the three ideal undirected directions. For example on rescaled compact sets at positive distance in angle from all of those radial directions, $`(I-\hat x\hat x^{\mathsf T}):dP`$ controls $`dm`$ up to a fixed factor there. Thus (5) excludes all angular mass away from the three upward directions in the open upper semicircle.

## 4. No horizontal mass

The angular estimate at positive heights alone would allow horizontal contributions along the wall in (2). A second argument is needed for the region $`|x|\le 3R`$, $`0<y<\epsilon R`$.

For almost every sample, at each unit column every sufficiently high contact meeting it has vertical projection at least $`\gamma>0`$ in absolute value. Here $`\gamma`$ can be half the smallest vertical component of the three upward directions. This is the fixed vertical strip assertion of the rays note. For any prescribed $`\eta>0`$ choose a fixed height $`L`$ so that the upper density of the columns failing this property above $`L`$ is at most $`\eta`$. This uses the stationary ergodic theorem for the countable choices of integer $`L`$, with conditional probabilities tending to zero. One can increase $`L`$ by a constant to test both endpoints.

At lower heights there is another cut estimate. For each unit column, the sum of all contact weights meeting the column below $`L+3`$ is bounded by a finite constant times the bottom load within a finite horizontal distance of the column. Use the downward sets in §2 of the currents note, starting with all free endpoints in this fixed box. Both constants depend on the column and the sample. Increase a fixed bound $`K`$ on both until the exceptional columns again have upper density at most $`\eta`$. We may do this for every integer $`L`$ simultaneously. All column tests depend on the packing alone. On these good columns the total low mass summed across the whole interval is $`O_K(\sum_{p\in W}|F_p|)`$ by bounded overlap, independent of $`R`$.

Bound all cells of exceptional columns by splitting the length measure into its squared horizontal and vertical projections. In the whole band the vertical part is at most $`C\epsilon R`$, by (1) integrated over horizontal lines. On exceptional columns the horizontal part is at most $`C`$ times the sum of their widths by the other integration. The remaining high edges have absolute vertical component at least $`\gamma`$ and are bounded also in trace by $`\gamma^{-2}`$ times their vertical part. Hence the total trace in the band divided by $`R`$ has upper limit at most
```math
 C'(1+\gamma^{-2})\epsilon+C''\eta .
```
The old wall contributes no horizontal edge measure. First let $`\eta`$ tend to zero, then $`\epsilon`$ tend to zero. The limit has no mass on the horizontal rays, by testing in open sets which include the bottom line. The exceptional column argument is simultaneous for all loadings obeying the assumptions, since the finite constants multiplying their own total reactions disappear on division by $`R`$.

## 5. The line identity

We have proved (2). Applying (4) on the rescaled plane gives the first identity of (3) since all boundary forces collapse to the origin by absolute summability. For the second, take a nondecreasing smooth function $`\zeta`$ rising from zero to one near $`b`$ and test (4) on
```math
 V(x)=n\,\zeta(n\cdot x)\chi(|x|/R).
```
For the derivative of the cutoff the limit is $`-\sum_l a_l (n\cdot d_l)_+`$. Indeed directions with nonzero projection have the appropriate limiting half-plane indicator. On a narrowing angular neighbourhood of zero projection, the absolute contribution tends to zero by Cauchy–Schwarz for positive matrices, the trace bound on the fixed rescaled annulus and (2) applied to $`n^{\mathsf T}P n`$. That limiting scalar measure gives zero to the two directions with zero projection. Hence this reasoning covers atoms on those directions.

For the term from $`\zeta'`$ take $`\chi`$ nonincreasing, so monotone convergence applies. The result after changing variables on each edge is the integral against $`\zeta'`$ of the left side of (3) as a function of the level. It follows that (3) holds almost everywhere in the level. At any level avoiding sites, even a dense set of projected sites presents no problem. To see this, apply (4) directly with a cutoff radius $`R`$ first and take the sharp step at the level for that fixed $`R`$. Only finitely many edges in the cutoff are involved, so the term is the sum over crossings with cutoff evaluated at their individual intersections. The same argument for the annular term uses (2), and the crossing sums increase to the whole sum as $`R\to\infty`$. Absolute summability deals with the reaction term. This proves (3) at every asserted level.
