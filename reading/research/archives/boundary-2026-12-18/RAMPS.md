> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/RAMPS.md) · source SHA-256 `8e6756f126efdd8bf38480610502f6b5ac9e1cd316d2c5f211c5700fe410cd51`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Choosing the ends when the row offsets vary

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This extends the construction in [SWEEP.md](SWEEP.md) to nonconstant phases on an arc. A useful feature is a bound for the **minimum** clearance at the top in terms of the largest absolute tangential error. No stationarity or scaled limiting array is needed.

## 1. Result in physical units

Use strictly filled globally minimizing polygons as in [PROOF.md](PROOF.md). Fix $`m\ge1`$ and suppose on $`L\to\infty`$ consecutive steps, with buffers of $`3m+20`$ indices, we have the distinct sites
```math
 x_{j,i}=p_i+(j/2+2a u_{j,i})e_i+(ja+d_{j,i})n_i,\qquad 0\le j\le m+1 .
```
Here $`a=\sqrt3/2`$, $`e_i=p_{i+1}-p_i`$, $`n_i=Je_i`$. Row zero is the wall with zero errors. All $`u,d`$ are in physical units and uniformly $`o(1)`$, with no restrictions on differences. Let
```math
 \tau=\max|u_{j,i}|,\qquad \kappa=\max\delta_i,\qquad
 G=\min_{0\le i\le L}(d_{m+1,i}-|u_{m+1,i}|).
```
The maxima include the buffers, the minimum uses the arc itself with indices $`0,\ldots,L`$. Take $`L`$ small enough that the listed indices and buffers are distinct on the cycle.

Then
```math
 \boxed{\quad
 G\ \le\ O_m\left(\tau^2+\sqrt\kappa+\sqrt{\tau/L}+1/L\right).
 \quad} \tag{1}
```
More precisely, if $`G>0`$ and $`\tau^2=o(G)`$ along a sequence then
```math
 (1/4-o(1))G^2\le (m+2)\left(am\kappa+16a(\tau+G)/L\right). \tag{2}
```
For example, on arcs with $`\kappa\le C/D`$, $`\tau=o(D^{-1/4})`$ and $`L\gg \sqrt D+D\tau`$ with the ratio tending to infinity, there is a top site with
```math
 d_{m+1,i}-|u_{m+1,i}|\le
 (2\sqrt{am(m+2)C}+o(1))/\sqrt D .
```
This follows from (2) on any subsequence exceeding that bound by a fixed multiple of $`D^{-1/2}`$. In particular the largest tangential error may exceed $`D^{-1/2}`$ by an unbounded factor here.

## 2. Two directional bounds

For the proof abbreviate
```math
 B_{j,i}=(d_{j,i}+u_{j,i})/2,\quad
 A_{j,i}=(d_{j,i}-u_{j,i})/2,\qquad R=\tau^2+\kappa .
```
The horizontal projections on the two diagonals above a pair of parents are $`\pm1/2+2a(u_{\rm child}-u_{\rm parent})+O_m(\kappa)`$, and the vertical projection is $`a+d_{\rm child}-d_{\rm parent}+O_m(\kappa)`$. Take the positive square root in separation, expanding as a function of horizontal projection. Thus
```math
 B_{j+1,i}\ge B_{j,i}-O_m(R),\qquad
 A_{j+1,i}\ge A_{j,i+1}-O_m(R). \tag{3}
```
In particular each $`A,B`$ is at least $`-O_m(R)`$ away from the outer buffers. The error here does not involve the square of the largest height.

Suppose (2) fails by a fixed positive multiple of $`G^2`$ along a subsequence. Then $`\kappa=O_m(G^2)`$, $`R=o(G)`$ and
```math
 \lambda=8(\tau+G)/L=O_m(G^2).
```
Truncate the top values by putting
```math
 b_i=\min(B_{m+1,i},\tau+G/2),\qquad
 c_i=\min(A_{m+1,i},\tau+G/2).
```
Both lie in $`[G/2,\tau+G/2]`$. Choose $`l_0`$ minimizing $`b_i+\lambda i/2`$, and $`r_0`$ minimizing $`c_i+\lambda(L-i)/2`$. We have $`l_0\le L/4,\ r_0\ge3L/4`$, by comparison to the two corresponding ends.

In row $`j`$ move precisely $`l\le i\le r-j`$, where $`l=l_0+1,\ r=r_0+m`$. The fixed left neighbours at $`i=l_0`$ have $`u_{j,l_0}\le b_{l_0}+O_m(R)`$ for all $`j`$ by (3), the lower bound on $`A`$ and $`u\le\tau`$. Similarly the fixed right neighbours at $`i=r-j+1`$ have $`-u_{j,r-j+1}\le c_{r_0}+O_m(R)`$, using the ascending diagonal with decreasing index. This is why the two endpoint choices use different top expressions.

## 3. Moving the patch

Choose a sufficiently small fixed $`\epsilon>0`$ and put
```math
 p=b_{l_0}+\epsilon G,\qquad n=c_{r_0}+\epsilon G,\qquad
 f_i=(p-\lambda(i-l))_+-(n-\lambda(r_0-i)_+)_+ .
```
The first term is only used for $`i\ge l`$. Each ramp has length at most $`L/8+1`$, since $`p,n\le\tau+G`$ for $`\epsilon<1/2`$. They are disjoint for large $`L`$. The negative displacement stays constant for $`i\ge r_0`$, and $`-\lambda\le f_{i+1}-f_i\le0`$ on the patch. In the top row of the moved sites, $`l\le i\le r_0`$, the two fixed upper sites satisfy
```math
 2B_{m+1,i}-f_i\ \ge (1/2-\epsilon)G-O(\lambda),\qquad
 2A_{m+1,i-1}+f_i\ \ge (1/2-\epsilon)G-O(\lambda).
 \tag{4}
```
Indeed on the positive ramp use $`2b_i\ge 2b_{l_0}-\lambda(i-l_0)`$, and on the negative one $`2c_{i-1}\ge2c_{r_0}-\lambda(r_0-i+1)`$. For the other comparisons use the lower bound $`G/2`$ on the truncated values.

Choose $`H=(1/2-3\epsilon)G`$ and $`\eta=\epsilon G/(m+1)`$. Use the same indicator $`I_{j,i}`$ as in §3 of the sweep note, one cyclic block of $`j+1`$ ones at $`-j,\ldots,0`$ modulo $`m+2`$. Set periodic corrections $`v_{j,i}`$ with $`v_{j,0}=0`$ by
```math
 \Delta v_{j,i}=\frac{H^2}{m+2}-\frac{H^2}2(\Delta I_{j,i})^2 .
```
These are $`O_m(G^2)`$. In the moved sites use the new tangential and normal errors
```math
 2a f_i+v_{j,i},\qquad (j+1)\eta+H I_{j,i} . \tag{5}
```
The maximum new normal error is $`(1/2-2\epsilon)G`$.

Between consecutive moved sites of the same row the squared length minus one divided by two is at least
```math
 \frac{H^2}{m+2}-ja\kappa-2a\lambda+o_m(G^2).
```
To check this, the horizontal step is $`1+2a\Delta f+\Delta v-ja\delta_{i+1}+O_m(G\kappa+\kappa^2)`$, and the vertical step is $`H\Delta I+O_m(\kappa)`$. Use $`\lambda,\kappa=O_m(G^2)`$. The displayed lower bound is positive by the fixed violation of (2) for sufficiently small $`\epsilon`$. At the two ends the outer horizontal projections gain at least $`2a\epsilon G-O_m(R+G^2)`$ by the fixed-neighbour bounds of §2. The horizontal steps are therefore all strict.

The two diagonals from moved parents to a moved child gain a normal step of at least $`\eta`$, with phase differences $`O_m(G^2)`$, by the nesting of indicators. For fixed upper sites above the moved row $`m`$ use (4). On the left boundary a moved site with a fixed upper-left neighbour has new $`d-u\le (1/2-2\epsilon)G-p+O_m(G^2)`$, strictly below the fixed neighbour's $`d-u\ge-O_m(R)`$. On the right boundary use $`d+u\le(1/2-2\epsilon)G-n+O_m(G^2)`$ with the fixed upper-right neighbour. The column of each rightmost moved site is at least $`r_0`$, so the negative ramp has reached $`-n`$. All these margins absorb the errors $`O_m(\tau^2+G^2+\kappa)=o(G)`$ in the two diagonal tests. Every moved child has both parents moved. Other sites are excluded as in §4 of the sweep note by the limiting hexagons.

For the wall, $`|f_i|=O(\tau+G)`$ may be much larger than $`G`$. Nevertheless the moved sites are strictly inside the old hull. In the local frame at $`p_i`$, horizontal coordinates within $`1/4`$ of zero have lower boundary given by the two adjacent sides, namely the maximum of zero and $`-x\tan\delta_i`$, and upper boundary bounded below by a fixed positive constant. For the last fact use convexity and the first-row site above each of the adjacent sides, or the inner disk. The lower boundary is $`O(\kappa)`$ there and the new height at least $`\eta`$. Thus the unmodified paths can be opened and the configuration contracted, contradicting global optimality. This proves (2).

If (1) failed, pass to a subsequence with $`G>0`$ and its ratio to the proposed scale tending to infinity. Then $`\tau^2=o(G)`$, $`\kappa=o(G^2)`$, $`\tau/L=o(G^2)`$ and $`G/L=o(G^2)`$, contrary to (2).
