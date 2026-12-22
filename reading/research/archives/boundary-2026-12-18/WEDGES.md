> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/WEDGES.md) · source SHA-256 `eb9de638be8d397ad9d34631a63c5a5dd4d73e92af4fba525258d6a98acbe29e`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Gaps of arbitrary length in the first row

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This note uses the typical limits of [SATURATION.md](SATURATION.md) and the strict polygon setting of [PROOF.md](PROOF.md). It does not assume every wall vertex touches an equilateral tip. Put $`a=\sqrt3/2`$, $`g(u)=\sqrt{1-u^2}`$. Translate the wall to
```math
 P_i=(i+1/2,0),\qquad T_i=(i,a),\qquad i\in\mathbb Z .
```
A tangent site means a non-wall site touching at least one wall vertex. They include the occupied tips $`T_i`$.

## 1. An eroded domain

Almost surely the remaining set $`Y`$ after deleting the entire wall is completely saturated in $`y\ge a`$. This is a separate assertion from saturation with the wall retained. At the finite level there are $`n-k`$ remaining sites, all at inner depth at least $`a`$. For every fixed $`h>0`$,
```math
 M(D-2a+2h)\le n-k+(h/a)k+o(k).
```
For $`h<a`$ this follows from (8) in [INCREMENT.md](INCREMENT.md). For $`h>a`$ use (1) in that note and the comparison below it. At equality $`h=a`$ use the bound for larger $`h`$ and take a limit. As usual $`k\sim\pi D`$.

If there is positive probability of a finite gain in a bounded box, apply the transfer argument of the saturation note with no artificial rows and with the old wall removed. Keep the original polygon as reference and take the projection depth $`H`$ larger than the window bound plus $`a+10`$. Every insertion lies at inner depth at least $`a-o(1)`$ before the projection by the local flat limit. For a point of the bounded window, support normals with bounded slack converge to the outward normal, so its signed depth converges to vertical height. With projection parameter $`\epsilon`$ the new sites and all retained sites have inner depth at least $`a-O_H(\epsilon)-o(1)`$. The displacements open the required vertical and horizontal equalities as there. The greedy selection gives a positive multiple of $`k`$ extra points independent of $`\epsilon`$, contradicting the displayed estimate for sufficiently small $`h`$. This proves the assertion.

In this eroded domain every tangent site can be lowered vertically to $`y=a`$, simultaneously or one at a time. For a check let $`X`$ be tangent at $`P_i`$ with offset $`u`$ and height $`g(u)`$. If another site at horizontal distance $`d<1`$ is weakly lower, its height differs by at most $`1-a`$. Thus $`1-d\le(1-a)^2`$ by separation. The wall obstacle profile is the periodic function $`g`$ of the offset to the nearest vertex. It is Lipschitz with constant $`1/\sqrt3`$. By unit periodicity the height difference is at most $`(1-d)/\sqrt3`$, giving squared distance at most $`d^2+(1-d)^2/3<1`$. A contradiction. Hence every such site is higher. Tangent sites have horizontal separation at least 1 from one another, and the lowering is legal. Any choice of these lowerings preserves complete saturation, by applying a putative gain after only the finitely many changes in and near its box.

## 2. The ordering between occupied tips

Almost surely there are occupied tips arbitrarily far in both directions. Otherwise stationarity reduces the issue to a sample with no tips, since the integer index of a first or last tip cannot have a translation-invariant subprobability of positive mass. On the event of no tips there is exactly one tangent at each wall vertex. Indeed every vertex has a limiting blocker, and separation of two sites on the same arc would force both tips. The offsets at consecutive vertices are nondecreasing. A decrease by $`s\in(0,1]`$ gives squared distance at most $`(1-s)^2+s^2/3<1`$. Stationarity on the event of no tips forces the offsets to be constant by equality of adjacent expectations. This contradicts the straight shifted row exclusion in [TRANSFER.md](TRANSFER.md). Almost every sample is a local limit of actual polygons, by membership in the support and diagonal extraction, so that exclusion applies.

Take consecutive occupied tips $`T_0,T_m`$ with $`m\ge2`$. For $`1\le i\le m-2`$ the wall vertex $`P_i`$ has exactly one tangent
```math
 X_i=(i+1/2+u_i,g(u_i)),\qquad -1/2<u_i<1/2 .
```
Put $`X_0=T_0,\ u_0=-1/2`$, $`X_{m-1}=T_m,\ u_{m-1}=1/2`$. Each of $`P_0,P_{m-1}`$ has exactly that one tangent since a second would occupy the missing tip. As before
```math
 u_0\le u_1\le\cdots\le u_{m-1},\qquad
 s_j=u_j-u_{j-1}\ge0,\quad \sum_{j=1}^{m-1}s_j=1 .
```

## 3. The wedge at a missing position

For $`1\le j\le m-1`$ take any nontangent non-wall site $`U`$ with $`|U-T_j|=\rho\le1`$. Write
```math
 U=T_j+\rho(v,g(v)),\qquad \rho>0 .
```
Then
```math
 \boxed{\quad u_{j-1}\le v\le u_j,\qquad
 U_y-a\ \ge\ g((1+s_j)/2)+\min(X_{j-1,y},X_{j,y})-a. \quad} \tag{1}
```
The angular inequalities are both strict when $`\rho<1`$. At most one nontangent non-wall site is in this closed unit disk. A site in one such disk belongs to no other such disk. In every nonempty gap at least one disk has a nontangent non-wall site **strictly inside**.

To see the angular estimate, put the missing tip at the origin and write the right flanking tangent as
```math
 X=(q,H),\qquad q=1/2+u_j\in(0,1],\qquad H=g(q-1/2)-a.
```
Here $`|X|\le1`$ by the unit arc and $`H\le\min(q,1-q)/\sqrt3`$. If $`D'=(v,g(v))`$, separation says $`|\rho D'-X|\ge1`$. Strict convexity of the squared distance along the radius and $`|X|\le1`$ imply $`|D'-X|\ge1`$, strictly if $`\rho<1`$. Equivalently
```math
 qv+H g(v)\le (q^2+H^2)/2 .
```
The concave left side equals the right at $`v=q-1/2`$ by the equilateral step $`D'-X=(-1/2,a)`$ there. It exceeds the right at $`v=1`$ since $`q^2+H^2<2q`$. This proves $`v\le u_j`$ and the strict form. Reflect for the other inequality.

The projection of $`U`$ lies between the flanking projections. For the right side, $`v\le u_j`$ implies $`\rho v\le\max(0,u_j)<q`$. The other side follows by reflection. Choose the horizontally nearer of the two flanking sites. The horizontal gap is at most $`(1+s_j)/2`$. Separation requires absolute vertical difference at least $`g((1+s_j)/2)`$. If $`s_j<1`$, both flanking heights above $`a`$ are at most $`(1-s_j)/\sqrt3`$, since $`1-s_j=(u_{j-1}+1/2)+(1/2-u_j)`$. This is strictly smaller than $`g((1+s_j)/2)`$ by concavity and the values at $`s_j=0,1`$. Hence $`U`$ is above the nearer one. At $`s_j=1`$ both flanks are tips. This proves the height inequality.

To prove strict occupancy somewhere, test the $`m-1`$ missing positions simultaneously in (2) of the saturation note. The only tangent sites at distance less than one from any of them are the $`m-2`$ sites $`X_i`$ with $`1\le i\le m-2`$. Each is strictly within one of both adjacent tips by the unit arc. No wall site is strictly within one. At least one more site must therefore occur. If $`m=2`$ this already gives a strict interior candidate in the unique disk. Each wedge has angular span at most $`\pi/3`$, strictly smaller unless $`m=2`$. For two radii in $`(0,1]`$ and angular separation at most $`\pi/3`$, the distance is less than one except when both radii are one and the angle is exactly $`\pi/3`$. This proves uniqueness including in the case $`m=2`$. Finally a site in two disks would have to be midway horizontally because $`|\rho v|\le1/2`$. Equality on the right would require $`u_j=1/2`$, only possible at the last missing position. This proves disjointness.

In particular the sites strictly inside these disks correspond to a nonempty subset of the positive jumps $`s_j`$. Their total shortage of height below $`2a`$ is at most $`a`$, since
```math
 (2a-U_y)_+\le a-g((1+s_j)/2)\le a s_j .
```
Every nontangent site of height $`<2a`$ lies strictly inside one such disk, by horizontal distance at most $`1/2`$ from the nearest potential tip and height less than $`a`$ above it. That tip cannot be occupied.

## 4. The two ends and an exact replacement

In a gap of length $`m\ge3`$ each of the two end disks, centred at $`T_1,T_{m-1}`$, contains a nontangent site. At $`T_1`$ either $`\rho<1`$ or $`\rho=1`$ and $`v>-1/2`$. At $`T_{m-1}`$ the corresponding upper endpoint $`1/2`$ is excluded.

For the left assertion, if there is no such site relocate $`X_1`$ to $`T_1+(0,\epsilon)`$ with $`\epsilon>0`$ sufficiently small. This clears $`T_0`$ and the wall strictly. The nearest remaining tangent to the right has abscissa greater than 2. No nontangent point interferes by the fixed gap and local finiteness. If instead there is a site with $`\rho=1,\ v=-1/2`$, relocate to $`T_1+(\epsilon,\epsilon/(2a))`$. The displacement is perpendicular to the directions to $`P_1`$ and this upper site, so both squared distances increase strictly by the squared step. It clears the other wall vertex and $`T_0`$ as well. Either change would remove the only limiting blocker at $`P_1`$. All new distances involving the moved site are strict, so the reflection and contraction argument applies to the approximating polygons. This is impossible. The other end follows by reflection.

Suppose there is **exactly one** strict interior candidate in a gap. Remove that candidate and $`X_1,\ldots,X_{m-2}`$ and fill all $`m-1`$ missing tips. This is a weak equal-count change in both $`S`$ and its eroded packing. Indeed the removed points include every site at distance strictly less than one from the targets. The newly occupied tip corresponding to the strict candidate has positive clearance from every nontangent survivor by uniqueness in its closed disk. Such replacements are possible simultaneously in any family of these gaps, since the affected disks have distinct candidates and the targets are separated. In the infinite case each finite subfamily works, and any finite gain in a resulting packing would already work after finitely many changes. Only gaps meeting the bounded window of the proposed gain or its neighbours matter, and each is finite.

If almost surely there is exactly one strict candidate in each nonempty gap, the resulting lower row is a full row. Moreover almost surely all the removed candidates had height strictly less than $`2a`$. Here is a counting proof of the last assertion. Match each tangent $`X_i`$ for $`1\le i\le m-2`$ in order to the missing positions with the candidate position skipped. Match the candidate to its position, and each occupied tip to itself. This bijects the marked sites with the integer slots, with horizontal distances bounded by two. Thus the mean marked count per unit length is one. All nontangent sites of height below $`2a`$ are included by §3, and all tangents are below $`2a`$. The mean count of non-wall sites below $`2a`$ is at least one, by (8) of the increment note or the argument in the tail note. By stationarity equality holds and there are no marked sites at height at least $`2a`$. The still possible case of two or more strict candidates in one gap prevents this direct replacement argument. The endpoint restrictions proved above hold without the one-candidate hypothesis.
