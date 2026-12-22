> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/GAPS.md) · source SHA-256 `c227d46da479905005c64c8179f1ac4828f9c4a35a7ac606a0010ffcb70b58bd`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Filling a gap between equilateral positions

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This argument uses a separate hypothesis on the first row, and the full angular capacity comparison (or just the counting consequence below). Its conclusions are about a typical local limit.

## Assumptions and conclusion

Use the strictly filled sequence of optimal unit polygons in [PROOF.md](PROOF.md), $`a=\sqrt3/2`$, $`k\sim\pi D`$. Suppose the following hold.

* In the local limit from a uniformly random wall vertex, every wall vertex touches an inward equilateral tip almost surely. It suffices that all but $`o(k)`$ vertices have a chosen reflection blocker within $`o(1)`$ of a tip of an incident edge.
* For each fixed $`h\in(a,2a)`$ the number of interior sites at depth less than $`h`$ is at least $`(h/a-1)k-o(k)`$. This is the relevant case of (22) of the draft https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/capacity-increments.md. It follows also from (8) in [INCREMENT.md](INCREMENT.md), by removing the sites shallower than $`h`$ and using the smaller diameter $`D-2h`$ for the rest. The single-site test in [SATURATION.md](SATURATION.md) gives an alternative proof of the existence and uniqueness of the substitute.

The wall in the limit consists of $`(i,0)`$ for all integers $`i`$, with tips $`(i+1/2,a)`$. A tip position is either occupied or missing. Missing positions are isolated since every vertex touches at least one tip.

**Proposition.** Almost surely each missing position has exactly one interior site between its two flanking tips at height less than $`2a`$. This site can be relocated to an arbitrarily small positive height above the missing tip position, with positive clearance to all other points. Such relocations are possible simultaneously in any finite window. The site at each tip flanking a missing position must have a unique upper contact after these relocations. This contact is strictly off both equilateral positions above it, with a quantitative estimate below. Distinct flanking tips require distinct upper contacts. Thus isolated gaps in the row cannot just be viewed as removable vacancies.

## Counting

Only the standard compactness of separated sets on bounded windows is required, as in [SUPPORTS.md](SUPPORTS.md). The probability law is invariant under unit horizontal translations by the uniform choice of root. The local mean number of interior points per unit interval with height $`<2a`$ is at least one. Indeed take a continuous cutoff in height equal to one through $`h`$ and vanishing by $`(h+2a)/2`$, supported away from the wall and between zero and one. In the horizontal direction use the weight $`(1-|x|)_+`$ which sums to one under integer translations. Averaging before passage to the limit counts each shallow interior point with weight $`1+o(1)`$ before division by $`k`$, by the local flat limit uniformly at bounded depth. Nearest boundary distance converges to vertical height there. This proves the assertion on letting $`h`$ tend to $`2a`$ from below.

Between successive occupied tips at distance 1 there is no other interior site below $`2a`$. Its vertical distance from the tips would be less than $`a`$, requiring horizontal distances greater than $`1/2`$ from both. Between successive tips at distance 2 there is at most one. In coordinates centred at the missing tip, let the two putative extra heights above it be $`t_1,t_2\in[0,a)`$. Required horizontal distances between the two fixed ends sum to at least
```math
 g(t_1)+g(t_2-t_1)+g(t_2),\qquad g(t)=\sqrt{1-t^2}.
```
This is concave on $`[0,a]^2`$. At $`(0,0)`$ the value is 3, at the other corners 2. Each point with both coordinates less than $`a`$ is a convex combination with positive weight at $`(0,0)`$, so the sum is greater than 2. This is impossible.

Assign the occupied tips to themselves and any extra site to its missing position. No extra site can project exactly onto an occupied tip. In a long interval the count differs from the number of assigned positions there by a bounded end error since each assignment moves its horizontal coordinate by at most one. The mean count and stationarity now force every missing position to be assigned almost surely, first at any one position and then simultaneously by countability.

## Room at the missing position

Centre coordinates at the missing tip $`T=(0,0)`$, so the neighbouring tips are $`(\pm1,0)`$ and the wall is at vertical coordinate $`-a`$. The extra site is $`(x,t)`$ with $`0<t<a`$ and $`|x|\le1-g(t)`$. Its distance $`r`$ to $`T`$ satisfies
```math
 0<r^2\le 2(1-g(t))<1,\qquad \epsilon=r(1-r)/10 .
```
Every other interior site, except the flanking tips, has distance greater than $`1+2\epsilon`$ from $`T`$. To prove this, a candidate of radius $`R\le1+2\epsilon\le1.05`$ has nonnegative height, and by separation from the two tips the magnitude of its abscissa is at most $`R^2/2`$. Thus its angular deviation from vertical is at most $`\arcsin(R/2)`$, and similarly for the extra site. If $`R\le1`$ the two deviations sum to less than $`\pi/3`$ so the distance between them is strictly below 1, impossible. For $`1<R\le1.05`$ the cosine of their angular separation is at least $`1/2-(R-1)`$, since the derivative of $`\arcsin(R/2)`$ is at most one there. Their squared distance is at most
```math
 R^2+r^2-rR+2rR(R-1)\le1-r(1-r)+4.15(R-1)<1,
```
again impossible.

Move the extra site to $`(0,H)`$ with $`0<H\le\epsilon`$. Its two distances to the flanking tips are strictly greater than one. All wall distances are strict as well. The preceding bound gives room to all other fixed sites. Missing positions are at least two apart, so any finite family of these replacements is feasible. Strict inequalities at the relocated sites pass to the actual sequence. Every regular local limit considered here can be obtained on all fixed windows from actual packings by a diagonal subsequence, since almost every limit is in the support of the limiting law.

## An exclusive upper contact

After accounting for all occupied and missing positions, every remaining interior point has original height at least $`2a`$. It lies at distance at least one from **every** tip position, strictly more than one from each missing one. This follows from the previous paragraph. Work in a fixed sufficiently large window. Translate coordinates again so the left flanking tip is $`X=(0,0)`$, the gap is to the right at $`(1,0)`$, and the two wall vertices below $`X`$ are $`(\pm1/2,-a)`$. Relocate the extra point in that gap to $`(1,\epsilon)`$. Relocate others in the window in the same way, each with its own positive height.

Some remaining upper point must be at distance one from $`X`$. If none is, move $`X`$ a small fixed amount vertically up. Its two wall contacts and any horizontal contact to the left open strictly and all other distances involving it remain strict. All movements carry over to the finite polygons. The right wall vertex below $`X`$ has no other possible reflection blocker after the change. In the original limit the only tangent there was $`X`$, since a different one on the unit arc would have to be the missing tip. In the modified limit all relevant distances are strict. Thus the reflection and contraction argument applies.

A point at distance one above $`X`$ has coordinates $`(u,g(u))`$ with $`|u|\le1/2`$. The upper bound on $`u`$ is strict because its distance from $`(1,0)`$ exceeds $`1+2\epsilon`$. More precisely,
```math
 u<1/2-2\epsilon.
```
Two distinct unit contacts in this arc would have to be its two endpoints, so the contact is unique. We show also
```math
 u+1/2>\epsilon^2/40 . \tag{1}
```

Set $`s=\epsilon^2/20`$, $`c=1/(2a)`$. No second remaining upper point is within $`1+3s`$ of $`X`$. In fact any such point has height at least $`a`$, so its deviation from vertical is at most $`\pi/6+8s`$ by the derivative of $`\arccos(a/R)`$ for $`R\ge1`$. Its horizontal coordinate $`v`$ is bounded by
```math
 v<((1+3s)^2+1-(1+2\epsilon)^2)/2<1/2-\epsilon .
```
On the positive side its angular deviation is therefore less than $`\pi/6-\epsilon`$, by the derivative of arcsine. Thus two such points have angular separation at most $`\pi/3+8s-\epsilon`$. This makes their distance at most $`2\sin((\pi/3+8s-\epsilon)/2)+6s<1`$, by projecting to the unit circle and using $`s=\epsilon^2/20`$, $`\epsilon\le1/40`$. This proves the claim.

If (1) fails, shift $`X`$ by $`(s,cs)`$. This strictly opens both wall distances since the displacement is perpendicular to the vector to the right wall vertex and has negative dot product with the other. At the upper contact,
```math
 u+c\,g(u)\le\tfrac43(u+1/2)
```
by the slope bound on $`g`$. Thus the squared length gains at least $`(4/3)s^2-(8/3)s(u+1/2)\ge0`$. In case of equality in the last estimate the slope inequality is strict, since $`g`$ is strictly concave and $`u>-1/2`$. If $`u=-1/2`$ the quadratic term alone gives a strict gain. The right extra point now has squared distance $`(1-s)^2+(\epsilon-cs)^2>1`$. The site to the left stays clear by its horizontal distance, and no other upper point can interfere by the $`3s`$ margin. This gives the same forbidden reflection. Hence (1) holds. Reflection of the argument handles the other end.

The exclusive contacts of two different flanking tips cannot coincide, because each has horizontal projection strictly within a half unit of its own tip. None can be moved to open all its contacts by a finite strict change of upper sites preserving strict clearance to the relocated extra sites. Otherwise we could make the same small vertical change of its flanking tip afterward. This last restriction does not assume that the upper contacts themselves occur in rows.
