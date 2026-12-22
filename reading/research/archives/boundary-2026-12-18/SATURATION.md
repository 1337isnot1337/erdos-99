> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/SATURATION.md) · source SHA-256 `67112acce7cf953deb5d9ab98d0670202e1069ad20e6d0318aa14489a6965df9`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Complete saturation at a typical boundary point

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

We work at the scale of the unit separation, with no rescaling in taking local limits. The result uses a fixed-step capacity estimate. A proof based on an external draft is given separately in [INCREMENT.md](INCREMENT.md).

## Statement

Let $`A_D`$ be separated planar packings of diameter $`D\to\infty`$, with convex hulls $`K_D`$ having $`k`$ unit sides, all vertices included. Assume $`D^{-1}K_D`$ after translation tends to the radius-$`1/2`$ disk, so $`k\sim\pi D`$ and the maximum turn tends to zero. Let $`M(d)`$ denote the maximum packing cardinality at diameter at most $`d`$. Use the hypothesis
```math
 \limsup_{D\to\infty}\frac{M(D+2h)-|A_D|}{k}\le\frac{h}{a}
 \quad \text{for every fixed }h>0,\qquad a=\sqrt3/2. \tag{1}
```
For diameter minimizers this follows from (1) in [INCREMENT.md](INCREMENT.md), or from the stronger capacity increment in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/capacity-increments.md, if one uses that draft directly. Indeed $`M(D-2\rho)<|A_D|`$ for every fixed $`\rho>0`$. Telescope their bounded increments in finitely many steps and let $`\rho\downarrow0`$.

Choose a uniform hull vertex as origin and its outgoing side and inward normal as axes. On bounded windows take any weak limit of the resulting laws of point sets. The limiting random set consists of a wall $`\mathbb Z\times\{0\}`$ and sites of height at least $`a`$. The law is invariant under unit horizontal translation. These are the same local compactness and depth observations as in [PROOF.md](PROOF.md) and [GAPS.md](GAPS.md). Write $`S`$ for this limiting packing and set
```math
 S^+= S\ \cup\ \{(i-j/2,-ja): i\in\mathbb Z,\ j=1,2,\ldots\}.
```

**Theorem.** Almost surely the packing $`S_m=S^+\cap\{y\ge-ma\}`$ is completely saturated in the closed half-plane $`y\ge-ma`$ simultaneously for every integer $`m\ge0`$, and $`S^+`$ is completely saturated in the full plane. That is, no finite subset can be replaced by a larger finite set with all distances at least one. Equality in the distances is allowed. This is stronger than excluding replacements with strictly positive margins.

In particular if $`T`$ is any finite trial packing in the relevant domain with unit separation, then
```math
 \#\{z\text{ in the old packing}:\operatorname{dist}(z,T)<1\}\ \ge\ |T| .
 \tag{2}
```
For otherwise remove the points in braces and add $`T`$. The strict comparison in the braces matters. Conversely (2) for all trial sets is equivalent to complete saturation.

## The extra rows and a displacement field

Fix any integer $`m\ge0`$ and include only the first $`m`$ extra rows, with all changed positions at or above height $`-ma`$ in the limit. Any improvement of the full-plane packing lies in the interior of such a window for some $`m`$. Proving the assertion for this countable collection suffices.

In the actual configurations, include temporarily the following $`mk`$ sites beyond the polygon before any displacement:
```math
 p_i-\tfrac j2 e_i-ja J e_i,\quad 1\le j\le m,\qquad e_i=p_{i+1}-p_i.
```
This is a list, for which we still have to check separation. On every bounded window near a hull vertex the new rows converge uniformly to the indicated triangular lattice. Potential violations away from the old packing can occur only at bounded index differences. Indeed the convex hull after scaling tends to a disk and every support normal is close to radial, so nearby boundary positions have bounded separation in unit steps. Distances from added sites to the old non-wall points are at least $`2a-o(1)`$.

Fix a window bound $`R>10`$ for a proposed change, independent of $`D`$. Choose $`H>R+2m+10`$. Centre $`K_D`$ at the origin used in the disk limit, set $`C=(1-2H/D)K_D`$, and write $`\Pi_C`$ for ordinary nearest-point projection on this convex set. Apply
```math
 F(x)=x+\epsilon(x-\Pi_C x),\qquad 0<\epsilon<1/10
```
to all sites including the proposed replacements. This never decreases a distance. Indeed $`\Pi_C`$ is 1-Lipschitz by the two minimizing projection inequalities, so the scalar product of the difference of the residuals with the original difference is nonnegative.

Locally at the boundary the map converges uniformly to
```math
 (x,y)\ \longmapsto\ (x,y+\epsilon\min(y-H,0)) . \tag{3}
```
As before $`y`$ is inward. In these coordinates multiplying near-wall positions by $`1-2H/D`$ translates them by $`(0,H)+o(1)`$, uniformly on fixed windows since $`-2p_i/D`$ tends uniformly to the local inward normal. Thus the scaled hull has local boundary $`y=H+o(1)`$ and stays above it, on any bounded window in the limit. Its nearest-point projections converge there to projection on the half-plane by the minimizing property, boundedness of the local projection distances and uniqueness. This proves (3).

Additionally displace the artificial sites by small amounts outward along the local normal, at most $`\epsilon^2`$. In each row use three distinct strictly positive levels, assigned by a proper coloring of the cycle. Take these levels as distinct fixed fractions of $`\epsilon^2`$. Use different fractions from these and from zero for the inserted sites of a proposed replacement, distinct from one another within each patch. Use the normal at the root vertex for all its inserted sites. No old retained site has this additional displacement.

In the absence of a patch the artificial rows are now separated with a positive margin from one another and the wall for sufficiently large $`D`$. Every limiting diagonal unit distance gains to first order in $`\epsilon`$ by (3). Every horizontal unit distance in an artificial row gains by the different levels. All other local distances were already strictly greater than one. Old retained sites remain separated by the projection inequality.

## Transferring a gain

Suppose a positive probability of limiting windows permit a finite gain. Fix $`R,m`$ and an upper bound for the numbers of sites deleted and inserted such that the probability remains positive. Require all changed positions to lie strictly in a fixed box $`(-R,R)^2`$, the insertions to have $`y\ge-ma`$ and the replacements to gain at least one. The levels used for additional displacements can now be chosen from a fixed finite list.

Choose $`\sigma>0`$ so that on an event of probability at least $`\alpha>0`$ there is such a gain with each distance involving an inserted site and any retained or other inserted site satisfying at least one of the following:
* the distance is at least $`1+\sigma`$,
* it is at least one and the absolute difference of heights is at least $`\sigma`$,
* the heights are equal and the distance is at least one.

This is possible since in each fixed witness only finitely many pairs within distance 2 have to be considered. One can use a countable union with $`\sigma\downarrow0`$. To make the measurability explicit one can restrict changed positions to smaller closed boxes exhausting the open one, fix the counts and the number of nearby old sites, and use closed distance inequalities for the finite variables. Equivalently mark the deleted points of the separated set with a binary mark, require exactly the prescribed number in the fixed smaller box and no others marked, and project the resulting compact condition onto the unmarked set. The inserted positions range over compact boxes, with the above finite union of closed pair conditions. A deleted mark cannot escape to infinity because all are required in the smaller box. The condition on retained points is closed by local convergence. Thus the countable choices suffice.

For all sufficiently small fixed $`\epsilon>0`$ in terms of these bounds, the prescription above opens every affected inequality in the limiting window strictly. For pairs with unequal heights within distance 2 the squared vertical gain from (3) is at least $`2\epsilon\sigma^2`$ when the second alternative is used. The extra displacement costs $`O(\epsilon^2)`$. For equal heights the two different levels open the distance even when the original horizontal difference was exactly one. Other nearby pairs have a fixed margin. All positions involved here with distance at most 2 are below $`H`$. More distant pairs cannot interfere for small $`\epsilon`$, since the change of position on the entire configuration is $`O_{H,m}(\epsilon)`$. The conclusions are uniform over the possible colors.

Each such limiting window has an open neighbourhood in the original space of local configurations on which the same change works for all sufficiently large $`D`$. Use a buffer outside the changed box to identify the finitely many old points in question. The artificial rows have the stated local limits. The chosen deleted labels can be identified by small disjoint neighbourhoods, and the inserted sites can use the fixed coordinates of the limiting witness. The strictness just proved and the uniform approximation to (3) justify this. Bounds on distances between retained old sites need no openness. By taking a finite subcollection of these open neighbourhoods of union probability at least $`\alpha/2`$, weak convergence gives at least $`\alpha k/3`$ suitable actual roots eventually. Here $`\alpha`$ and the bound on the window are independent of the choice of sufficiently small $`\epsilon`$. This order of choices is essential. Existence of a single improving picture in the support would not suffice for a weak improvement.

By greedy selection at mutual distances greater than $`10R+10m+100`$ we can use at least $`\beta k`$ roots at once, with $`\beta>0`$ independent of $`\epsilon`$, by the packing bound for points in a fixed disk. No two different changed patches interfere. This provides at least
```math
 |A_D|+(m+\beta)k
```
points. Every inserted or artificial point before displacement lies in $`K_D+B(0,ma+o(1))`$ since its local limiting height is at least $`-ma`$. Every old point has distance at most $`2H`$ from $`C`$ for large $`D`$, using the homothety. Thus the common diameter is at most $`D+2(ma+C_0\epsilon)`$ for a fixed $`C_0`$ and sufficiently large $`D`$. Take $`\epsilon`$ so small that $`C_0\epsilon/a<\beta`$. This contradicts (1), proving the theorem.

## Consequences

The assertion persists for all the domains under arbitrary simultaneous finite changes of $`S`$ preserving the point count and separation in the upper half-plane, provided they respect the added rows. Indeed any greater count after such a change is a greater count before it, by composition. It also persists if disjoint equal-count changes are performed on infinitely many locally finite patches, each legal by itself, with no conflict between changed and unchanged positions in other patches. Any finite witness to a gain would already use just finitely many changes and their neighbours. This last claim requires the finite subfamilies to be legal. For example, relocating arbitrarily many isolated missing-tip substitutes to their tip positions works once each substitute is the only point at distance less than one from its target.

In particular a missing tip flanked on both sides by occupied tips always has a substitute even without the global first-row assumption of [GAPS.md](GAPS.md). By (2) for the single point, some old site lies strictly within distance 1. Relative to the tip, write this site as $`(x,h)`$, with $`h\ge0`$ because of the wall, and put $`\rho=\sqrt{x^2+h^2}`$. The two flanking tips imply $`2|x|\le \rho^2`$. Thus $`|x|<\rho/2`$ and the angular spread of all candidates is less than $`\pi/3`$. Two distinct candidates would have distance strictly below one by the cosine rule. The same single-point test applies above any complete triangular subarray with a complete row immediately below and two flanking tips in the next row.
