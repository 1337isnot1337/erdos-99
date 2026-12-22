> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/CLIP.md) · source SHA-256 `3dbd99fc9dde834151442f2108b13841f4d247de717e4e30aa5c80013e7a9d0f`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A comparison using the mean height in place of the curvature ratio

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

Use the cyclic array hypotheses of §1 of [THRESHOLD.md](THRESHOLD.md). The constants bounding the normalized turns can have arbitrary ratio here. As there, $`r_j=|u_j-u_{j-1}|`$, $`V_j=\sum_{l\le j}r_l`$ and $`z_j=h_j-V_j`$ in the limit. For every fixed $`m`$ take **any** partitions into intervals of lengths between $`L_D`$ and $`2L_D`$ as in §4 of that note. In particular
```math
 L_D\to\infty,\quad q L_D\to0,\qquad
 \max_{j\le m,i}|t_{j,i}-2a q u_j|=o(q^2 L_D).
```
Take empirical laws on one such interval in each polygon and pass to weak limits at fixed $`m`$ as in the threshold note. Let $`A`$ be $`a`$ times the limiting mean normalized turn, $`E_j=\tfrac12\mathbb E|\Delta z_j|^2`$, and $`\mu_j=\mathbb E z_{j,0}`$, where $`\Delta`$ is a unit horizontal difference. The laws are stationary in the horizontal variable, $`z_j\ge0`$ with $`z_0=0`$, and $`E_j\ge Aj`$.

**Conclusion.** At every fixed $`m`$ with $`M=V_m>0`$ there is an interval law with
```math
 \boxed{\quad
 \sum_{j=1}^{m} 2r_j\,\mathbb E\big[z_{j-1,0}
       +(z_{j-1,0}-2(M-V_{j-1}))_+\big]\ \ge\ M^2/2.
 \quad} \tag{1}
```
In particular $`\sum_{j\le m}r_j\mu_{j-1}\ge M^2/8`$ and $`\mu_{m-1}\ge M/8`$. The conclusion is uniform over the choices of partitions. By the threshold result $`M\ge\sqrt{a c_*/2}\,(m-1)`$. Thus the complete array is impossible if the upper bound for the mean residual on these intervals is $`o(m)`$ for a sequence of depths. The result is about the **first** moment. Exceptional entries arbitrarily large compared with $`m`$ need not be excluded to use it.

## 1. Clipping and the energy loss

For any such law put
```math
 T_j=2(M-V_j),\qquad H_j=(z_j-T_j)_+ .
```
Use the original side indices. Each child in $`H`$ is at least both of its parents, $`H_0=0`$ and $`H_m=z_m`$. Indeed in $`z`$ on the step to row $`j`$ the straight child is at least its parent and the other is at least the parent less $`p_j=2r_j=T_{j-1}-T_j`$.

Write $`E_j^H=\tfrac12\mathbb E|\Delta H_j|^2`$ and $`B_j=\mathbb E(z_{j,0}^2-H_{j,0}^2)`$. A parent of residual $`v`$ has straight and other children of residuals $`x\ge v`$, $`y\ge(v-p_j)_+`$. Define
```math
 f(x,y)=xy-(x-T_j)_+(y-T_j)_+ .
```
This is nondecreasing in each variable on the nonnegative quadrant. If $`v\ge p_j`$ and $`L=(v-T_{j-1})_+`$, then $`f(v,v-p_j)=v^2-L^2-p_j(v+L)`$. Indeed the second clipped factor is $`L`$, and when it is positive the first is $`L+p_j`$. If $`v<p_j`$ then $`f(x,y)\ge0\ge v^2-L^2-p_j(v+L)`$. By stationarity
```math
 0\le E_j-E_j^H=B_j-\mathbb E f(x,y)
 \le B_j-B_{j-1}+p_j\mathbb E(z_{j-1,0}+H_{j-1,0}).
```
Since $`B_0=B_m=0`$, this bounds the sum of the losses by the left side of (1).

## 2. Spending the remaining height

Set all new leading phases below row $`m`$ equal to $`u_m`$, including the phase of the moving wall. Use $`H_j`$ as the new base height below the top. The physical top height in scaled units is $`H_m+M`$. Thus a further height up to $`M`$ is available **additively** on every column as long as it is nonnegative and nondecreasing along both edges.

Fix $`0\le s<m`$. Use additional height zero below row $`s`$, the alternating values $`0,M`$ at row $`s`$ with a uniformly random parity, and the constant $`M`$ at every later row. This is admissible. Averaging over parity eliminates the cross term on every individual horizontal step. It yields expected energies $`E_j^H`$ for $`j\ne s`$ and $`E_s^H+M^2/2`$ for $`j=s`$.

Consequently some interval law must satisfy the stronger necessary condition
```math
 \sum_{j=0}^{m-1} (Aj-E_j^H)_+\ge M^2/2.\tag{2}
```
Indeed if the sum is smaller, mix the $`m`$ choices of $`s`$ with probabilities strictly above $`2(As-E_s^H)_+/M^2`$ to beat every required energy, including that of the wall. Since $`E_j\ge Aj`$, the sum in (2) is at most the sum of the clipping losses through $`m`$. This proves (1) once the comparison transfers.

## 3. Finite realization

Suppose no interval law satisfies (2). Compactness then gives a uniform positive margin to (2) in the opposite direction on all intervals for large diameters. More explicitly, use the actual heights $`h^{(D)}_j`$ to form $`(h^{(D)}_j-V_j-T_j)_+`$ and evaluate the sum from the empirical energies and mean normalized turns on each interval. Failure of a uniform margin gives a violating subsequential law by boundedness in all the fixed rows and continuity. We may choose the probabilities separately on each interval, using the margin to give all $`m`$ rows a uniform strict gain. All leading phases stay the same across the full cycle.

Use the indicated additional heights with independent choices of $`s`$ and parity in blocks of a large fixed length $`R`$. Use an empty lower strip of width $`m+2`$ at each end of each block, setting the whole height below the top to zero there. To restore the two upward inequalities, take minima with both children from the top down, truncating the actual top at zero from below only for these minima. Set a remainder of length less than $`R`$ to zero on all variable rows. Before buffering, the child inequalities hold up to uniform $`o(1)`$ at fixed $`m`$ by the old diagonal inequalities and the clipping rule. Thus the interior change from the minima is $`o(1)`$ except within $`O_m(1)`$ columns at each end. These statements apply also when a parent or child is in the wall. The losses in the energy means are $`O_m(1/R+R/L_D)+o(1)`$. The buffer keeps different blocks separate. The variance of each mean is $`O_{m,R}(1/L_D)`$, so a simultaneous satisfactory choice exists on each interval separately.

The actual top is at least $`M-o(1)>0`$. Interpolate a sufficiently small fixed fraction toward heights $`(j+1)M/(2m+2)`$ on all rows below it. This preserves the energy gains, makes the diagonal margins uniformly positive in scaled units, and gives the wall strictly positive scaled height. The tangential corrections of §5 of the threshold note then give strict horizontal distances. In detail, at each row add $`q^2 w_i`$ to $`2aq u_m`$, with increments of $`w_i`$ canceling the difference of $`\frac12(\Delta h)^2-ja\delta_{i+1}/q^2`$ from its interval mean on the new heights, including the last outgoing edge. These corrections return to zero on each interval and are $`O_m(q^2 L_D)=o(q)`$. The other separation and containment checks of that note apply without change. This contradicts global optimality.

## 4. Two different choices of intervals

In contrast, the law constructed by the vanishing-change argument in [PRICE.md](PRICE.md) has $`\mu_j=O(\sqrt j)`$. It therefore satisfies the strict reverse of (1) for all sufficiently large $`m`$, even if it has arbitrarily large individual entries. At a fixed such $`m`$, the same holds for all empirical laws in a neighbourhood of that law. The interval laws obstructing a common phase reset at depth $`m`$ must be sought elsewhere. The two tests change the phases in different ways. Nothing proved here requires the same intervals to obstruct both tests.
