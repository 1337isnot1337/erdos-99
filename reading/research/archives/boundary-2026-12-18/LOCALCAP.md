> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/LOCALCAP.md) · source SHA-256 `5683f759fd00a71229e48011358c7684272b534e303568b8c941d233d266a77d`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A bound on clearance to all deeper points

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

For the first row we can dispense with the top row, the rate of the old tangential errors, and the square of those errors in the estimate of [RAMPS.md](RAMPS.md). We also give a direct two-position test without any row hypothesis.

## 1. Statement

In the strictly filled minimizing polygons of [PROOF.md](PROOF.md) put $`o_i=p_i+e_i/2+a n_i`$ for the ideal first-row slots, $`a=\sqrt3/2`$. Suppose on $`L\to\infty`$ consecutive indices there are distinct sites
```math
 x_i=o_i+2a u_i e_i+d_i n_i,\qquad \max(|u_i|+|d_i|)=o(1).
```
Use fixed buffers of ten indices at either end with the same property. Let $`\kappa`$ be the maximum turn on the buffered arc and $`Z`$ all remaining non-wall points, excluding the listed first row and its buffers. Then
```math
 \boxed{\qquad
 \min_{i,\ z\in Z}|o_i-z|\le1+O(\sqrt{\kappa}+1/L).
 \qquad} \tag{1}
```
The minimum uses the unbuffered interval. In contrast to the vertical ceiling estimate of [CEILINGS.md](CEILINGS.md) there is no $`O(D^{-1/2})`$ bound assumed on the heights. The conclusion here is about a minimum on the arc. It does not assert a positive proportion of such close points in each single row.

Suppose (1) fails. Pass to arcs on indices $`0,\ldots,L`$ with
```math
 \min_{i,z\in Z}|o_i-z|\ge1+r,\qquad
 r\to0,\quad Lr\to\infty,\quad \kappa=o(r^2).
```
Use any such $`r`$ below the minimum excess. From the two endpoint distances of the old site,
```math
 d_i\ge g(1/2-2a|u_i|)-a\ge (1-o(1))|u_i|,\qquad g(t)=\sqrt{1-t^2}.
```

## 2. Admissible shifts within a slot

Take a signed $`f=o(1)`$ and consider the position
```math
 o_i+2a f e_i+h n_i,\qquad 0<h\le (r+|f|)/100 .
```
For nonnegative $`f`$ require $`f\le1.1\max(r/8,u_i)`$, and for negative $`f`$ require $`-f\le1.1\max(r/8,-u_i)`$. Then all distances to $`Z`$ are strictly greater than 1.

If $`|f|\le r/3`$ this follows by the triangle inequality. Otherwise reflect coordinates if needed and take $`f>r/3`$, so $`u_i>0`$ and $`f\le1.1u_i`$. Any potential conflict has $`z-o_i=s e_i+t n_i`$ with $`s^2+t^2=1+o(1)`$. Then $`t\ge a-o(1)`$ and $`|s|\le1/2+o(1)`$. Indeed the two adjacent old first-row sites bound the horizontal coordinate and the minimum depth of an interior point is at least $`a`$. Put
```math
 b=2as/t,\qquad c=(s^2+t^2-1)/(2t) .
```
Thus $`|b|\le2`$ and $`c>0`$. The old separation gives
```math
 c\ge d_i+b u_i-\frac{4a^2u_i^2+d_i^2}{2t}\ge(0.99+b)u_i
```
eventually, by the height bound and the uniform smallness of the old errors. It suffices to have $`c-b f>h`$. For $`b\ge0`$ the left side is at least $`0.79u_i`$. For $`-1/2\le b<0`$ it is at least $`0.49u_i`$. For $`b<-1/2`$ it exceeds $`f/2`$. Each lower bound exceeds $`h\le0.04 f`$. This proves the claim.

## 3. Two reciprocal ramps

Put $`\lambda=10^{-9}`$, $`b_i=\max(r/8,u_i)`$, $`c_i=\max(r/8,-u_i)`$. Choose $`s`$ maximizing $`1/(r+b_i)-\lambda i/2`$, and $`t`$ maximizing $`1/(r+c_i)-\lambda(L-i)/2`$ on $`[0,L]`$. Since the inverse heights are at most $`1/r`$, we have $`s=o(L)`$ and $`L-t=o(L)`$.

Move wall sites on $`s+1\le i\le t`$ and first-row sites on $`s+1\le i\le t-1`$. For the first ramp at index $`i`$ use $`B=b_s`$ and $`k=i-s-1`$, for the second use $`B=c_t`$ and $`k=(t-1-i)_+`$. Define
```math
 R(B,k)=1.02\left(\frac1{1/(r+B)+\lambda k}-r\right)_+,\qquad
 f_i=R(b_s,i-s-1)-R(c_t,(t-1-i)_+).
```
These two ramps have disjoint supports of length $`O(1/r)`$, eventually much less than the interval length. At all changed first-row indices $`f_i`$ meets the requirements in §2. For example
```math
 \frac1{r+b_i}\le\frac1{r+b_s}+\frac\lambda2(i-s).
```
For $`i\ge s+2`$ the positive ramp is at most $`1.02 b_i`$. For $`i=s+1`$ we have $`b_s\le b_{s+1}+O(\lambda(r+b_s)^2)`$, hence $`b_s\le(1+o(1))b_{s+1}`$ by $`b_s\ge r/8`$. The negative ramp has the reflected estimates.

Write $`M_i=r+|f_i|`$ and $`b=1/1000`$. From the reciprocal formula
```math
 -2\lambda M_i^2\le f_{i+1}-f_i\le0,\qquad M_{i+1}/M_i=1+o(1).
```
Indeed the derivative of $`1/(x+\lambda k)`$ has magnitude $`\lambda/(x+\lambda k)^2`$ and consecutive positive reciprocals have ratio tending uniformly to one. The positive part preserves the bound including the end step at zero.

## 4. The two rows

Use new wall points $`p_i+2a f_i e_i+h_{0,i}n_i`$ and new first-row points $`o_i+2a f_i e_i+h_{1,i}n_i`$ with
```math
 h_{0,i}=b M_i(1+(i\bmod2)),\qquad
 h_{1,i}=b M_i(4+(i\bmod2)).
```
The two sites in each column are displaced by the same tangential amount. The first-row heights fall within §2. Each moved same-row step gains squared length at least
```math
 (b^2-8a\lambda-o(1))M_i^2>0
```
relative to one. In fact the vertical step is $`(\pm b+o(1))M_i`$, the horizontal step at least $`1-4a\lambda M_i^2-O(\kappa)`$ and $`\kappa=o(M_i^2)`$. Every moved first-row site's two wall neighbours are moved. Their corresponding tangential differences are $`O(M_i^2)`$ and the vertical step exceeds $`a`$ by at least $`(2b-o(1))M_i`$. Both diagonals are strict.

At the left end, $`f_{s+1}=1.02 b_s>0`$ and $`f_{s+1}-u_s\ge0.02 b_s`$. Both initial same-row steps therefore gain horizontal length, including the frame errors $`O(\kappa)`$. Against the fixed first-row point $`x_s`$, the new wall site $`p_{s+1}'`$ gains the required diagonal clearance. In the frame of $`p_s`$ the horizontal gap to it is
```math
 1/2+2a(f_{s+1}-u_s)+O(\kappa)
```
and the vertical gap is $`a+d_s-h_{0,s+1}+O(\kappa)`$. We have $`h_{0,s+1}\le 0.002(r+1.02b_s)<0.019 b_s`$. Since $`d_s\ge0`$, the leading linear term of half the squared length excess is at least $`a(0.02-0.019)b_s-O(\kappa)>0`$, and quadratic terms are nonnegative. At the right end $`f_{t-1}=f_t=-1.02 c_t`$ and $`u_t-f_{t-1}\ge0.02 c_t`$. The final same-row steps and the diagonal to $`x_t`$ are strict by the same bounds with reversed tangential direction. The diagonal there uses $`f_t`$.

All other wall and listed first-row pairs are separated by the local lattice picture. A site of $`Z`$ cannot interfere with the moved wall, since any limiting contact would be within distance less than one of one of the two old first-row sites there. The bounds against the moved first row were proved in §2. The wall stays strictly inside the hull by the two side test at the end of the ramps note. As there, open the remaining paths and contract. This proves (1).

## 5. An exact two-position test with no first row assumed

For each vertex $`p_i`$, let $`s=\sin(\delta_i/2)`$, $`c=\cos(\delta_i/2)`$ and
```math
 \Delta_i=1-c+\sqrt3\,s .
```
For all sufficiently large strict optimizers in this setting one has
```math
 \boxed{\quad
 \#\{y\in Y:\min(|y-o_{i-1}|,|y-o_i|)<1+\Delta_i\}\ge3 .
 \quad} \tag{2}
```
Here $`Y`$ is the entire old interior. The radius is strict. This bound is a count of nearby points, not a count of sites above a prescribed first row.

Use the inward bisector for the vertical coordinate at $`p_i=(0,0)`$. The two neighbours have coordinates $`(\pm c,s)`$ and the reflection is $`p^*=(0,2s)`$. The two adjacent ideal tips are exactly
```math
 o_\pm=(\pm(c/2-as),s/2+ac)=p^*+(1-\Delta_i)v_\pm,\qquad
 v_\pm=(\pm1/2,a).
```
Thus $`Q_\pm=p^*+v_\pm`$ are at distance one from $`p^*`$ and each other. The displacement $`\Delta_i`$ to each is the minimum distance from that old tip to the exterior of the open unit disk about $`p^*`$. This statement of sharpness concerns the displacement of each individual position. It does not assert optimality of the radius in (2) as a packing theorem.

If there are at most two sites in the count, delete them and if necessary enough other interior sites to delete exactly two. Use $`Q_\pm`$ and the reflected corner. A retained interior point is at distance at least one from each $`Q_\pm`$, by the triangle inequality. Equality with $`Q_\pm`$ is possible only for $`p^*+2v_\pm`$, by equality in the triangle inequality. Each $`Q_\pm`$ has squared distance $`2-c+2as>1`$ from its nearer original wall neighbour, and the other original wall sites apart from $`p_i`$ are also strictly clear by local convergence. The new sites lie strictly in the hull. No retained interior point is within closed distance one of $`p^*`$. Otherwise in a limiting frame it would lie on the upper unit arc of half-angle $`\pi/6`$ about vertical, since $`Y`$ was separated from $`p_i`$ and had height at least $`a`$. It would be within distance at most $`2\sin(\pi/12)<1`$ of one of the two limiting $`Q_\pm`$, impossible.

Move $`Q_\pm`$ a common small positive multiple of $`(\pm a,-1/2)`$ respectively. This direction is perpendicular both to the contact with $`p^*`$ and to the only possible retained equality there. Those squared distances increase by the squared displacement, and the horizontal separation of the two new tips increases strictly. All strict distances remain strict by finiteness. Finally move $`p^*`$ slightly further in to open its two remaining side contacts and use the path construction. This contradiction proves (2).
