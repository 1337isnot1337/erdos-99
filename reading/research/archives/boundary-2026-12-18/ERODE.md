> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/ERODE.md) · source SHA-256 `ea6073aa54780e1d9189f22ab94fd6c80497a3eb56ab59c0f6d612165b8f49ef`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Moving before eroding the first layer

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

A shallow cut counts points as originally placed. One can also make changes throughout a strip before taking the cut. Here we obtain a spacing and direction restriction for the points near the inward equilateral positions, and a quantitative restriction on the alternating-gap case.

## 1. The mean loss of an arbitrary change in a strip

Use the law of a typical wall limit $`S`$ in [SATURATION.md](SATURATION.md), with the wall at $`y=0`$ and $`a=\sqrt3/2`$. Suppose a planar unit-separated set $`Z`$ is coupled with $`S`$ stationarily for horizontal integer shifts. Suppose $`Z\subset\{y\ge t\}`$ for a fixed $`t>0`$ and $`Z,S`$ agree above some fixed finite height $`H`$. Then the mean net loss satisfies
```math
 \boxed{\quad
 \mathcal D(S,Z):=\mathbb E\big[\#(S\cap Q)-\#(Z\cap Q)\big]\ge t/a,\quad
 Q=[0,1)\times[0,H+1].
 \quad} \tag{1}
```
Increase $`H`$ if necessary so $`H>t+10`$. In particular the rule producing $`Z`$ need not be determined by a fixed finite neighbourhood. The mean in (1) refers to the entire limiting law. A conditional version is given below.

Here are details of the transfer. For a long fixed integer $`L`$, take in the local frame a rectangle of width $`L`$ and top $`H'\in(H+2,H+3)`$. Use a left coordinate $`s\in(0,1)`$ and right coordinate $`s+L`$. Choose $`s,H'`$ so there are almost surely no sites of either packing on the vertical lines (also at shifts by two) or the top line. This is possible by integration. The proposed gain in this block is the count of $`Z`$ inside it after removing a strip of width two at both ends, minus the count of $`S`$ throughout the whole block, excluding no bottom sites. Its expectation is at least
```math
 -L\mathcal D(S,Z)-O_H(1)
```
by stationarity and a bounded count on the end strips. In defining the loss, using a horizontal interval $`[s,s+L)`$ does not change the expectation by periodicity of the mean measures.

Delete the old sites through height $`H'`$ in this rectangle and insert the indicated sites from $`Z`$. Locally they agree with the retained top surroundings above $`H`$ wherever needed for a separation check. In particular any pair crossing the upper seam with one point below $`H`$ has vertical distance greater than two. The vertical ends have a buffer. Before using the proposal on a finite polygon, use the outward map $`F`$ of §2 of the saturation note, with projection depth $`H+10`$ and parameter $`\epsilon`$. Apply $`F`$ to everything and give only the newly inserted sites pairwise different additional outward levels in $`(0,\epsilon^2)`$. Keep these distinct within a block. For each fixed sample and block, for all sufficiently small positive $`\epsilon`$ the limiting proposal has strict separation involving the insertions. In fact each unequal-height contact in range gains in first order by the projection map and each horizontal contact gains by the unequal levels. The retained old sites remain separated. All these strict checks on insertions and on the finite membership tests for deletions hold in open neighbourhoods of the original frame of $`S`$ when using the fixed proposal. Pre-displacement depth of insertions is at least $`t-o(1)`$.

More explicitly, for any prescribed integer count gain threshold consider the coupled samples attaining it. The subset with the strict checks at a given $`\epsilon`$ has probability tending to the probability of that event as $`\epsilon\downarrow0`$, by the pointwise assertion. Neighbourhoods in the space of $`S`$ alone covering it can use any one of the witnessing $`Z`$ patterns at a time. Their union has at least this probability and one may retain a finite subcollection up to arbitrary probability error. Thus for fixed $`L`$ and arbitrarily small $`\epsilon`$ the average of the best available gains over the roots of the approximating polygons is at least $`-L\mathcal D(S,Z)-O_H(1)-1`$ in the lower limit. Use weak convergence for the finitely many open threshold sets and sum the tail probabilities of the bounded integer gain, choosing the probability errors sufficiently small depending on $`L`$. Deleting everything in the rectangle gives a bounded fallback even for a root with no chosen proposal.

In the finite polygons define each rectangle by its root frame, including all points of depth through its horizontal top line on the inward side of the supporting edge. Use roots spaced at $`L+10`$ steps with a possible longer final interval of fewer than $`2(L+10)`$ steps. Rotate the whole root choice by a uniform cyclic offset. The expected sum of the available gains is the number of roots used times their average, so take at least this sum. In the unused gaps delete any old sites of inner depth less than $`t`$, at a cost $`O_H(1)`$ per gap except $`O_H(L+1)`$ in the final gap. These are uniform estimates for fixed $`L`$ and large polygons by the local straight-chain limit. In detail, all sites of bounded depth are within bounded distance of a wall vertex. Frames a fixed number of steps apart converge to parallel frames separated by exactly that many horizontal units. Thus deletion regions on distinct blocks do not overlap, inserted sites from distinct blocks cannot conflict, and shallow sites in the gaps are confined to bounded-width strips plus the stated final exception. Each remaining old site has depth at least $`t-o(1)`$, including at the upper seam. Apply the common $`F`$ and the additional levels as above. All final sites lie in the old hull eroded by $`t-O_H(\epsilon)-o(1)`$, since old displacements are bounded by $`2(H+10)\epsilon`$ and the support slacks on bounded windows tend to the local heights.

The diameter bound is therefore $`D-2t+O_H(\epsilon)+o(1)`$. By the outward capacity comparison in §7 of [INCREMENT.md](INCREMENT.md), at any fixed smaller erosion $`t'>0`$ there can be at most $`n-(t'/a)k+o(k)`$ sites in diameter $`D-2t'`$. Here $`k`$ is the wall count. To see this directly, expand an optimal set at $`D-2t'`$ by any fixed $`t''<t'`$ in radius, and use the fact that the new diameter is below $`D`$. Divide the count by $`k`$, first pass to the polygon limit, then take $`\epsilon`$ small, $`t'\uparrow t`$ and $`L\to\infty`$. This proves (1).

**Conditional version.** On invariant subpopulations with dense projected heights of the lattice at infinity or with irrational primitive horizontal period, (1) holds conditionally. In fact use [SURFACE.md](SURFACE.md) for each typical sample, translating $`Z`$ down by $`t`$. Its surface count is $`\sigma+t/a`$ less the sample mean loss by the ergodic theorem, since the changes are confined to fixed height. The comparison at infinity works directly for dense heights and by a vanishing upward adjustment after adding artificial rows to $`S`$ for irrational period, as in §4 of [TRIPLES.md](TRIPLES.md). The probability-one assertion is simultaneous in the comparison packing, so the additional randomness in $`Z`$ is allowed.

## 2. Direction conflicts near the bottom

Erase the wall and subtract $`a`$ from heights. Use horizontal coordinates in which the first-row tips are $`(i,0)`$. Denote the remaining set by $`Y`$. Fix $`0<h<10^{-4}`$ and $`h\le\eta\le1/100`$. Call sites of height $`<\eta`$ low. Each is within $`2\eta`$ horizontally of a unique integer, and there is at most one per integer. Indeed the horizontal distance from the nearest original wall vertex is at least $`\sqrt{1-(a+\eta)^2}>1/2-2\eta`$ by separation. Two low sites assigned to the same index would be too close.

Write $`s=2\sqrt h`$. At a low site $`x`$ of index $`i`$ mark a requirement for sign $`+`$ if some non-low $`y\in Y`$ has
```math
 |y-x|\le1+2s,\qquad (y-x)_x<-s/5.
```
Mark a requirement for sign $`-`$ if instead some such neighbour has horizontal component $`>s/5`$. Both requirements may occur. An incompatible interval is a set of consecutive low indices $`[i,j]`$ with a requirement for $`+`$ at $`i`$ and for $`-`$ at $`j`$, allowing $`i=j`$. Let $`R_L`$ be the maximum number of pairwise disjoint incompatible intervals in $`[1,L]`$. Then
```math
 \boxed{\quad \liminf_{L\to\infty}\mathbb E R_L/L\ge h/a .\quad} \tag{2}
```
This also holds under the conditioning in §1. For a fixed $`h`$, this requires positive horizontal density even on taking the threshold for a low site as small as $`h`$.

Indeed the same number $`R_L`$ of low indices can be deleted to hit all incompatible intervals. Choose the right end of an interval with earliest right end, discard all hit intervals, and repeat. Each next chosen interval begins after that right end. Delete also the last index in the block if low, and assign nondecreasing signs along each retained consecutive run of low indices, respecting the requirements. This is possible since a forced positive followed by a forced negative would leave an unhit incompatible interval. Use signed displacements $`(\pm s,h)`$ at all retained low sites, with the chosen signs. All non-low sites remain at their old positions.

For consecutive moved sites the horizontal gap is unchanged or increased, and their height difference is unchanged. For nonconsecutive indices the gap exceeds one even after both changes. For a non-low site in range, write $`(u,v)`$ for its difference from the original low site and $`\xi`$ for the chosen sign. Then $`\xi u\le s/5`$, $`v\le1+2s`$, so the increase in squared distance is at least
```math
 s^2+h^2-2s^2/5-2h(1+2s)>0 .
```
More distant sites cannot interfere by the norm of the shift. Every remaining height is at least $`h`$. Tile the line with blocks, choosing the starting residue uniformly and the sign assignment deterministically within each run. This gives a stationary coupling in the original frame, with loss at most $`1+(\mathbb E R_L+1)/L`$ including the erased wall. Apply (1) with $`t=a+h`$ to prove (2).

## 3. Isolated gaps on both sides

Suppose almost surely each missing tip has two occupied neighbours. By [GAPS.md](GAPS.md) each such missing position $`j`$ has a unique substitute $`U_j`$ below height $`a`$ in the translated coordinates of §2. Define $`r_j=|U_j-(j,0)|`$, $`e_j=r_j(1-r_j)/10`$. Fix $`0<E\le1/100`$. Call a missing position bad if $`e_j<E`$. Write $`b`$ for the probability the index zero is bad, and $`d`$ for the probability it and the next index are both occupied. Then
```math
 \boxed{\quad 3b+2d\ \ge\ E^4/(256a).\quad} \tag{3}
```
Here one can also use any of the conditional versions where both (1) and the isolated-gap description hold. In particular if the two types alternate then the distribution of $`r_j`$ at a missing position comes arbitrarily close to zero or one. There cannot be a uniform positive margin to both endpoints.

To see this, delete the substitutes of the bad positions, all their occupied neighbours and every occupied site adjacent to another occupied site. This costs at most $`3b+2d`$ in mean. Move all good substitutes to $`(j,E)`$. All sites other than the tip sites and substitutes are at height at least $`a`$ and are called upper sites. They have distances greater than $`1+2E`$ to each good missing position by the estimate in the gap note. Hence the new substitutes are clear of them and each other.

Put $`s=E^2/8`$, $`h=s^2/4`$. Every remaining occupied site $`X=(i,0)`$ has good missing neighbours on both sides. At most one upper site is at distance $`\le1+2s`$ from $`X`$. Indeed for any such site write $`(u,v)`$ for its difference from $`X`$. Comparison with both missing positions shows
```math
 |u|<((1+2s)^2+1-(1+2E)^2)/2\le1/2-E .
```
Thus two candidates would have angular separation at most $`2\arcsin(1/2-E)`$ as seen from $`X`$, since both radii are at least one. Projecting to the unit circle and paying both radial errors bounds their distance by $`1-2E+4s<1`$.

Move $`X`$ by $`(\pm s,h)`$ horizontally away from this one candidate if present (choose either sign in a tie). Squared distance to it increases by at least $`s^2-2h(1+2s)>0`$. All remaining upper sites are farther away than the norm of the change plus one. Distinct moved tips stay apart by horizontal distance, and to the moved substitutes squared distance is at least $`(1-s)^2+(E-h)^2>1`$. This is a stationary change. All sites are at height at least $`h`$ in the translated frame, proving (3) by (1) with $`t=a+h`$.

This argument controls the frequency of bottom obstructions, without yet excluding simultaneous clustering at many different small scales.
