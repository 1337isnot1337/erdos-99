> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/INCREMENT.md) · source SHA-256 `6f4e65abe9162355c29ee7e517465db02520b3cabdc79b117302dbacbeee05f1`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A fixed-step proof of the capacity estimate used for saturation

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This is a verification and simplification for a fixed step in a known preprint result. The orientation lemma and the end rectangles come from Mikarmk's https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/logarithmic-bound.md §§1–5. The displacement for a prescribed normal component uses the turning of the radial direction, as in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/capacity-increments.md §3. Here we need only a fixed change of diameter with a little-oh error. Straight cuts and averaging the loss on the discarded strip suffice. The proof below does not use the stronger quantitative error or the recursion on wedges in that draft.

Write $`a=\sqrt3/2`$ and let $`M(D)`$ be the maximum number of unit-separated points of diameter at most $`D`$. For each fixed $`s>0`$ we prove
```math
 M(D-2s)\ \ge\ M(D)-\frac{\pi s}{a}D-o(D). \tag{1}
```
For $`D_n\to\infty`$ and $`h>0`$ apply this at $`D=D_n+2h`$, $`s=h+\rho`$ with $`\rho>0`$ fixed. Then $`M(D_n-2\rho)<n`$. Divide by $`k\sim\pi D_n`$ and let $`\rho\to0`$. This gives exactly the increment hypothesis of [SATURATION.md](SATURATION.md). The reverse estimate in §7 below gives the counting hypothesis of [GAPS.md](GAPS.md). Inequality (1) alone would bound the difference of capacities in the other direction.

## 1. Geometry and one measure of lattice error

Let $`A`$ attain $`M(D)`$ and $`K=\operatorname{conv}A`$. Lattice averaging yields $`|A|\ge \pi D^2/(4a)`$. Oler's inequality $`|A|\le |K|/a+\operatorname{per}(K)/2+1`$ and the perimeter bound $`\pi D`$ give $`|K|\ge\pi D^2/4-O(D)`$. The support function calculation in [OPPOSITE.md](OPPOSITE.md) after killing the first harmonic gives two concentric bounding disks of radii $`D/2\pm O(\sqrt D)`$. It uses just the area and perimeter identities, with side lengths multiplying the jumps in the support derivative for nonunit edges. In particular, for any point of $`K`$ having support slack $`O(1)`$ in a direction $`n`$, the angle between $`n`$ and its radial direction is $`O(D^{-1/4})`$ by the inner and outer disks. The same is true of boundary normals.

Enlarge $`A`$ by greedily adding sites at distance greater than one from all previous ones in the closed 5-neighbourhood of $`K`$ until unit disks cover it. This terminates by separation. No sites are added in $`K`$ by maximality, and only $`O(D)`$ are added in the outer strip. Triangulate the enlarged set by Delaunay triangles. Its convex hull contains the 4-neighbourhood of $`K`$ by the covering and the support function test. Each triangle meeting $`K`$ has circumradius at most one. Otherwise from a point of the intersection go toward the circumcentre at most two units to find a point whose closed unit disk lies in the open circumdisk, contradicting the covering. Indeed if the centre is closer take the centre itself. Hence all side lengths in these triangles are in $`[1,2]`$ and all angles in $`[\pi/6,2\pi/3]`$.

Put $`e_T=\sum_{\text{sides of }T}(\ell-1)`$. Write $`\mu(U)`$ for the sum of $`e_T`$ over triangles meeting $`U\subset K`$, and $`\nu`$ for the measure placing this mass at the barycentre of each triangle meeting $`K`$. Then
```math
 \mu(U)\le\nu(U+B(0,3)),\qquad \nu(\mathbb R^2)=O(D). \tag{2}
```
Here is the count. The number of triangles meeting $`K`$ is at least $`2|A|-O(D)`$ by Euler, since the outer hull and triangles not meeting $`K`$ involve only the $`O(D)`$ added vertices. The largest angle estimate gives area at least $`a/2`$ with equality only at side triples $`(1,1,1)`$ and $`(1,1,\sqrt3)`$. The sum of area excesses is $`O(D)`$ by the diameter bound $`D+10`$ for the extended hull. Near the equilateral triple the area has strictly positive first derivatives in each side, so controls $`e_T`$ by a constant factor. Away from both triples use compactness. Near the second triple, the opposite neighbour on the long edge has area excess bounded away from zero or misses $`K`$. Indeed it cannot be near either equality case by the long side and the Delaunay opposite-angle test. The neighbour exists by the 4-unit reserve. This accounts for all errors since each neighbour is used at most three times.

## 2. The local orientation lemma

We include the compactness argument because closeness for individual small triangles gives insufficient control of a long translation. Write $`\Lambda`$ for the unit triangular lattice. Map each triangle affinely to a positive unit triangular face in $`\Lambda`$, using an orientation-preserving map $`F_T`$ with derivative $`A_T`$. Let $`Q_T`$ be the polar rotation. Changing a map by a symmetry changes the range by a lattice translation and a rotation by a multiple of $`\pi/3`$. The angle bounds and the cosine rule give
```math
 |A_T|\le C,\qquad |A_T-Q_T|\le C e_T .
```
At a common edge the maps can be taken to agree along that edge. The tangential derivatives then agree and $`|Q_T-Q_{T'}|+|A_T-A_{T'}|\le C(e_T+e_{T'})`$. On a convex disk of sufficiently small total error the maps can be chosen consistently throughout. Every enclosed vertex has degree six by its angle sum. Continuing across the incident edges around such a vertex gives the identity since the six images fill the six lattice sectors about the same lattice vertex. These circuits generate continuation around any loop in the disk, by contracting the loop across the finite triangulation. The spread of the derivatives there is at most $`C\mu`$ along simple paths of triangles.

Here is the comparison needed even when the total error on a disk is large. For sufficiently small fixed $`\delta>0`$ assign to a disk $`B(z,r)`$ a rotation $`B`$ modulo $`\pi/3`$ provided
```math
 B(z,r)\subset\operatorname{int}K,\qquad
 \mu(B(z,l))\le\delta l \quad(1\le l\le r),\quad r\ge1. \tag{3}
```
Two such rotations differ by at most $`C/r`$ modulo $`\pi/3`$ if the radii are between $`r/2`$ and $`r`$ and the overlap contains a disk of radius $`r/8`$. If the total mass on such a disk is $`o(1)`$, its local derivative rotations are within $`O(\mu+1/r)`$ of the assigned one, modulo the same ambiguity.

For a trial $`B\in SO(2)`$, choose the branch $`Q_T`$ closest to $`B`$. Let $`\chi`$ be an even smooth angular cutoff equal to one within $`\pi/18`$ and zero beyond $`\pi/15`$ with values in $`[0,1]`$. For $`k\in\Lambda^*`$ define
```math
 \psi_k(x)=\chi(\arg(Q_T B^{-1}))\,e^{2\pi i k\cdot(Bx-F_T(x))},
 \qquad V_k=\psi_k(B^t+A_T^t)k .
```
The cutoff removes ties and the exponential ignores lattice translations. Across edges, jumps are bounded by $`C_k(e_T+e_{T'})`$. This follows from the consistent choice near the support of the cutoff if the errors are small, or boundedness otherwise. Inside a triangle the divergence has the factor $`2\pi i(|B^t k|^2-|A_T^t k|^2)`$. Thus on any open disk $`U`$ inside $`K`$
```math
 |\operatorname{div} V_k|(U)\le C_k\mu(U) \tag{4}
```
as measures, using also the uniform edge and area bounds. In this display the absolute value denotes total variation.

Use the $`B`$ maximizing the minimum modulus of the averages of $`\psi_k`$ over the disk, for the six shortest nonzero dual vectors. The maximum depends continuously on the disk parameters by boundedness and continuity in $`B`$. For arbitrarily small fixed $`\xi>0`$ it exceeds $`1-\xi`$ under (3) if $`\delta`$ is small enough. Otherwise take $`\delta_j\to0`$. On bounded radii the consistent maps make the maximum tend to one by comparison with any of the local rotations. Continuity from radius 1 gives intermediate disks with maximum exactly $`1-\xi`$, radii $`r_j\to\infty`$. Pass to the unit disk by $`x=z_j+r_j y`$ with maximizing $`B_j\to B`$.

The piecewise constant fields $`Q_T^6`$ converge in measure to one constant after extraction, since their variation on the unit disk is $`O(\mu/r_j)=o(1)`$ by the jump estimate and the BV Poincaré inequality. The nonvanishing averages then force one limiting branch in the nonzero cutoff, so $`A_T`$ converges in measure to a constant rotation $`R`$. Extract weak star limits $`f_k`$ of all $`\psi_k`$ in $`L^\infty`$. For the six selected $`k`$ their averages are nonzero. In distributions $`r_j^{-1}\nabla_y\psi_k\to0`$ by boundedness. Its interior formula and jumps of total mass $`O_k(\mu/r_j^2)`$ after this division give
```math
 (B^t-R^t)k f_k=0 .
```
Consequently $`R=B`$ and the cutoff tends to one in measure. Now $`\operatorname{div}_y V_k`$ tends to zero in total variation by (4), and $`V_k-2\psi_k B^t k`$ tends to zero in $`L^1`$. Thus $`B^t k\cdot\nabla f_k=0`$.

The determinants of any two of these fields converge distributionally to the determinant of their limits. To see this on an interior rectangle, smooth with a sufficiently small mollifier at each stage, changing the bounded fields by $`o(1)`$ in $`L^1`$ with divergence still $`o(1)`$ in $`L^1`$. For the first field $`U`$ put
```math
 P(x,y)=-\int_{x_0}^x U_2(t,y)\,dt+\int_{y_0}^y U_1(x_0,t)\,dt
```
from the lower left corner. Then $`P`$ is bounded and $`\nabla P=(-U_2,U_1)+o_{L^1}(1)`$ by integrating the divergence. Take an $`L^1`$ convergent subsequence by BV compactness. For a second field $`W`$, replace the determinant by $`\nabla P\cdot W`$ and integrate by parts against a smooth compactly supported test. The term with $`\operatorname{div}W`$ vanishes in the limit. The product $`PW`$ passes to the limit by strong $`L^1`$ and weak star convergence. Integrating back gives the determinant of the limits, since the limiting $`P`$ has bounded gradient and the limiting $`W`$ is divergence free. This argument is bilinear and applies to complex fields as well.

For nonparallel $`k,l`$ the determinant result and $`\psi_k\psi_l-\psi_{k+l}\to0`$ in $`L^1`$ give $`f_{k+l}=f_k f_l`$. Using $`(k+l,-l)`$ too gives $`f_k=f_k|f_l|^2`$. Thus almost everywhere all the nonzero-index coefficients vanish together or all have modulus one, using a third direction for parallel indices. Their common modulus has zero distributional derivative along two independent directions by the equation for $`f_k`$ and constancy along parallel lines. It is constant, hence one by the averages. For two independent indices, use coordinates $`s=JB^t k\cdot y`$, $`t=JB^t l\cdot y`$. Locally the relation has the form $`a(s)b(t)=c(s+t)`$ almost everywhere. Integrating in one variable against a smooth test with nonzero integral against that coefficient gives a smooth representative for the other coefficient by convolution. Differentiation along $`(1,-1)`$ gives $`a'/a=b'/b`$, a common pure imaginary constant. The constants agree on overlaps and for all nonzero indices by pairing independent directions. Thus
```math
 f_k(y)=c_k e^{2\pi i\omega JB^t k\cdot y},\qquad |c_k|=1,\quad\omega\in\mathbb R .
```
The convergence is strong in $`L^2`$ by the norm bound. Taking $`(B'_j)^t=\exp(-\omega J/r_j)B_j^t`$ cancels this phase up to a constant of modulus one and a uniform $`o(1)`$ on the disk. The branch choices agree off a set of relative area tending to zero. The six average moduli now tend to one, contradicting maximality at $`1-\xi`$.

For two overlapping disks, their six phases are within mean squared distance $`2\xi`$ of constants of modulus one. The same holds on the common subdisk with a fixed larger factor. Rotate one range by a lattice symmetry to match branches where both cutoffs are positive. This symmetry is the same throughout since $`4\pi/15<\pi/3`$. The ratio of the uncut phases there is $`e^{2\pi i k\cdot(B_1-B_2)x}`$ with the aligned choices. The complement has relative measure $`O(\xi)`$, and the mean modulus errors from removing the cutoffs are small. Hence the latter exponential has average modulus at least $`1/2`$ on the common subdisk for sufficiently small $`\xi`$. Integration along lines or the divergence theorem gives $`|(B_1-B_2)^t k|\le C/r`$, proving comparison.

Finally on a disk of total error $`o(1)`$ choose consistent maps. Their derivatives are all within $`C\mu`$ of a rotation $`P`$ in one fixed branch, matching the chosen $`B`$ where the cutoff is nonzero. This is possible because the local rotation spread is $`o(1)`$ and the support of the cutoff leaves a fixed margin to a branch change. The uncut phase $`\Phi=e^{2\pi i k\cdot(Bx-F(x))}`$ has average modulus at least $`1-2\xi`$ in the sense $`|\dashint\Phi|\ge1-2\xi`$. Integrating $`\nabla\Phi=2\pi i\Phi (B-P)^t k+O_k(\mu)`$ and using the boundary estimate gives $`|B-P|\le C(\mu+1/r)`$. This completes the local lemma.
## 3. Straight cuts in charts

Fix $`0<p<1/100`$ small. All powers of $`D`$ below tend to their limits with $`p,s`$ and other fixed constants held fixed. Constants with just a subscript $`s`$ are independent of $`p`$. Choose a scale
```math
 D^{.90}\le T\le D^{.91}
```
such that $`\nu`$ in the inner depth band $`[T/4,6T]`$ is $`o(D)`$. This follows by (2) and disjoint choices at ratio 32. Parameterize the boundary by $`\sigma=(D/2)\arg(x)`$ modulo $`\pi D`$ using the centre of the two disks. Arclength divided by parameter length tends to one uniformly, by the bounds on radii and normals.

Take fixed $`B_0\ge 1/p`$ and a fixed integer $`b`$ sufficiently large in terms of $`s,p`$. Put $`N=bB_0`$. Divide the parameter circle into equal groups of length $`G`$ between $`NT`$ and $`2NT`$, then each group into $`b`$ equal intervals of length $`L=G/b`$. In a group use coordinates based at radius $`D/2`$ at its middle angle, with $`y`$ radially outward and $`x`$ tangential in increasing angle. On $`|x|\le 2G`$ the upper graph $`y=f(x)`$ has
```math
 |f|=O(G^2/D)=o(T),\quad |f'|\le C(G/D+D^{-1/4})=O(G/D)
```
by the bounding disks and normals. The graph exists by convexity and the inner disk. The same holds on each interval in its own chart with $`L`$ in place of $`G`$. At depths $`O(T)`$ in these charts the inner depth in $`K`$ equals the negative local ordinate up to $`o(T)`$, by the bounding disks. Changes of chart inside a group modify ordinates by $`o(T)`$ on this scale, and abscissae are changed by a translation up to $`o(T)`$.

Discard a group if $`\nu`$ in $`|x|\le 2G`$, $`-5T\le y\le -T/2`$ exceeds $`\eta T`$, with $`\eta>0`$ sufficiently small in terms of the fixed parameters. These boxes have bounded overlap and are in the chosen band. Discarded groups have length $`o(D)`$.

In each remaining group choose the following lines.

1. A segment across $`|x|\le G`$ at some level in $`[-4T,-3T]`$ in the group chart.
2. For each of the $`b`$ intervals a vertical segment in its own chart within $`T/3`$ of its centre line, from $`y=-.9T`$ down to the first segment.
3. In each interval chart, candidate horizontal cuts across $`|x|\le L`$ at levels $`y=-t`$, $`T\le t\le 2T`$.

Require (3) at every centre on these segments for all radii up to $`T/40`$. This is possible, with all but a fraction $`\le p`$ of the levels available in step 3. Indeed all disks enlarged by 3 remain in the group box. Project its measure onto the line perpendicular to the segment. A failure gives projected mass $`>\delta l`$ within projected radius $`l+3\le4l`$ at the corresponding parameter. Covering these exceptional parameters by triples of disjoint intervals, or using the one-dimensional maximal inequality, bounds their length by $`C\eta T/\delta`$. The intersection points in 2 and 3 exist in the stated ranges by the chart estimates.

Take $`r=D^{.20}`$. All assigned rotations on disks of radius $`r`$ at the chosen centres equal a common rotation $`R`$ modulo $`\pi/3`$ up to $`O(1/r+N/T)`$. Double the radius to $`T/40`$ using a final factor in $`[1,2]`$, then compare at most $`O(N)`$ overlapping disks along the connected segments using §2. One can choose $`R`$ on the first segment before choosing the cuts.

Impose one more condition on $`t`$: $`\nu`$ in the $`2r`$-neighbourhood of the cut is at most $`C_p r`$ for a sufficiently large constant. This removes at most another $`p`$ fraction by integration in $`t`$. Mark unit pieces of the cut bad if the disk of radius $`r`$ at their midpoints has $`\mu>D^{-.19}`$. Partition from one end, allowing a shorter last piece. By (2) and multiplicity $`O(r)`$ at most $`O_p(r^2 D^{.19})=O_p(D^{.59})`$ pieces are bad.

Put $`H=D^{.12}`$. For any two sites $`z,z'`$ of $`A`$ within $`3H`$ of the same good piece we have
```math
 \operatorname{dist}(z-z',R^{-1}\Lambda)=O(H D^{-.19})=o(1). \tag{5}
```
Indeed on the disk of radius $`r`$ the consistent maps have derivatives within $`O(D^{-.19}+1/r+N/T)`$ of $`R`$ in a common choice of branch. Integrate on the segment and use that both site images are lattice vertices.

## 4. Prescribing the displacement

Let $`n_0`$ be the outward centre direction of the group, $`n`$ the outward centre direction of an interval. Some nonzero $`u\in R^{-1}\Lambda`$ has $`|u|=O(1/p)`$ and $`|u\cdot n_0|\le p`$. To see this, project a square array of side $`\lceil 5/p\rceil+1`$ in lattice coordinates and take two adjacent projected values with the smallest gap. Thus $`|u\cdot n|\le 2p`$ for large $`D`$. Exclude intervals with
```math
 |u\cdot n|<p|u|G/D .
```
The fraction excluded is $`O(p+1/b)`$ since the absolute derivative of $`u\cdot n`$ in the circle parameter is at least $`|u|/D`$ throughout the group and its sign is constant. In each remaining interval take a signed multiple $`w`$ of $`u`$ with
```math
 -s-6p\le w_y\le -s-4p,\qquad |w|\le C_s D/(pG)<H.
```
The interval of target projections has width $`2p`$. Take $`v=w+p n`$. By choosing $`b\ge C'_s/p^2`$ large enough we ensure
```math
 |v|(C L/D+C D^{-1/4})\le p,\qquad
 (|w|+s+20)\operatorname{osc}_{[-L,L]} f\le C_s p L, \tag{6}
```
where the first $`C`$ can be any fixed absolute constant needed for the normal estimates. These bounds are uniform in the cut level.

For all points of the chart in $`K`$ with $`|x|\le L`$ and $`y\ge-2T`$, translating by $`v`$ gives inner depth at least $`s`$. For a support inequality of initial slack at least $`|v|+s`$ this is immediate. Any normal of a closer support differs from $`n`$ by at most $`C(L/D+D^{-1/4})`$ by the two disks, since $`H+s=o(\sqrt D)`$. Now $`v_y\le-s-3p`$ and (6) apply.

## 5. Counting the loss on a cut

Trim $`D^{.85}`$ of circle parameter at each end of each remaining interval. Let $`[d,e]`$ be the projections of the trimmed boundary arc on its own $`x`$-axis. Then $`e-d=(1+o(1))L`$. The rectangle with columns $`[d,e]`$ and $`-2T-s-10\le y\le \max f`$ and its 2-neighbourhood are inside the original untrimmed angular interval for large $`D`$. Indeed varying height by $`O(T)`$ changes the projected endpoint of a boundary ray at slope $`dx/dy=O(L/D)`$ by $`O(TL/D)=O_{p,s,B_0,b}(D^{.82})`$, which is smaller than the trim. Hence the rectangles for all operations are disjoint and separated.

Choose an available $`t`$ such that the number of $`A`$ in $`d\le x\le e`$,
```math
 -t-s-7p\le y\le-t
```
is at most $`(s/a+O_s(p)+o(1))L`$. Indeed the integral of the count is at most $`(s+7p)`$ times the number in a rectangle of width $`e-d`$ and height $`T+s+7p`$. Apply Oler's inequality and divide by the measure $`\ge(1-2p)T`$ of available levels. This only needs averaging on a straight strip.

Set $`W=2(|w|+s+20)`$. Delete all old points in the counted strip. In $`y>-t`$, $`x\in[d,e]`$, delete the old points in the two end columns of width $`W`$ and translate the others by $`v`$, with the following exception. Discard, before translating, points within $`3H`$ of a bad unit piece. By packing this last loss is
```math
 O_p(D^{.59}H^2)=O_p(D^{.83})=o(T).
```
In the two rectangles of common height range
```math
 -t+2\le y\le \min_{[-L,L]} f-s-4
```
and respective width ranges
```math
 [d+2,d+W+v_x-2],\qquad [e-W+v_x+2,e-2]
```
insert lattice translates, using an independent shift by averaging for each rectangle. They contain at least their total area divided by $`a`$. Both rectangles have inner depth at least $`s`$, for the graph slopes are $`o(1)`$ and disks of radius $`s`$ about their points lie in $`K`$. Their total width is $`2W-8`$. The old end columns contained at most
```math
 2W(t+\max_{[-L,L]}f)/a+O(T+W)
```
points by Oler. The loss from the end columns is therefore $`O_s(T+W+W\operatorname{osc} f)=O_s(pL)+o(L)`$ by (6) and $`B_0\ge1/p`$.

## 6. Separation and summation

The inserted rectangular arrays are separated from the central translated array by horizontal clearance 2, from deeper points by vertical clearance 2, and from unchanged points outside $`[d,e]`$ by horizontal clearance 2. The central array also has horizontal clearance at least 2 at the outside endpoints. Consider an old point $`z`$ to be translated and a retained lower point $`z'`$ in these columns, $`y'\le-t-s-7p`$. If the new distance is less than 1 then $`z`$ lies within $`O_s(1)`$ of the cut and $`|z-z'|\le |v|+1`$. The piece above or below $`z`$ is good, so by (5)
```math
 z+w-z' \text{ is within }o(1)\text{ of } R^{-1}\Lambda.
```
Its vertical component is at least $`p`$ by the projection interval. The nearby lattice vector is nonzero. Thus $`|z+w-z'|\ge1-o(1)`$, and adding $`pn`$ increases its square by at least $`3p^2`$. This contradicts the supposed conflict. The unchanged lower points themselves retain their separation.

Finally delete all remaining old unmoved points of depth less than $`s`$. There are only $`O_s(pD)+o(D)`$ such points. Indeed any such point projects to a boundary point at distance $`<s`$. Unless that boundary point belongs to a discarded arc, an end trim, or a bounded length $`O_s(1)`$ next to an endpoint, the point would have been in a processed column at $`y>-t`$. The total excluded length is $`O(pD)+o(D)`$ by the discarded group and interval estimates, $`D^{.85}=o(T)`$ and the bounded distortion of arc parameter. The number of arc components is $`O(D/T)`$. Use a unit mesh and bounded packing count in disks of radius $`s+2`$.

All remaining points have inner depth at least $`s`$ in $`K`$, so their diameter is at most $`D-2s`$ by extending each chord both ways. The total count lost is at most
```math
 (s/a+O_s(p)+o(1))\pi D .
```
Letting $`p`$ tend to zero gives (1).

## 7. Moving outwards and copying the strip

For completeness the same straight cuts give the reverse inequality
```math
 M(D+2s)\ \ge\ M(D)+\frac{\pi s}{a}D-o(D). \tag{7}
```
Let $`p<s/20`$ and use the charts and parameters above. Use a signed multiple $`w`$ in §4 with $`s-6p\le w_y\le s-4p`$ and again put $`v=w+pn`$. The same bounds (6) apply. The translated points lie in $`K+B(0,s)`$. Indeed support slacks at least $`|v|`$ present no problem and the other normals are within $`C(L/D+D^{-1/4})`$ of $`n`$, giving translation projection at most $`s-2p`$.

In the central columns $`d+W\le x\le e-W`$ choose an available level $`t`$ for which the number of sites with
```math
 -t-s+7p\le y\le-t
```
is at least $`(s/a-O_s(p)-o(1))L`$. To see this, integrate over all levels first. Every point in the central columns with $`-2T\le y\le -T-s`$ contributes $`s-7p`$ to the integral. This rectangle lies in $`K`$ and contains at least its area divided by $`a`$ minus $`O(T+L)`$ sites by maximality. Otherwise empty it and refill with a lattice translate after trimming 2 from every side. Unavailable levels have measure $`\le2pT`$ and point count $`O_s(L)`$ on each by separation. Dividing the remaining bound by $`T`$ proves the assertion. One may take $`t`$ off the finite set of endpoint equalities since the averaging holds for the essential supremum and the counts are integers.

Retain all old points with $`y\le-t`$. Move old sites above that level in the central columns by $`v`$, and add translated copies by $`v`$ of the just counted sites, keeping their originals. Omit every translated image whose source is within $`3H`$ of a bad piece, at the same cost $`o(T)`$ as before. Erase the two upper end columns and fill the two end rectangles of §5. These rectangles have clearance 2 to old points below $`-t`$ and to the translated list at their sides. Their loss estimate is unchanged. Outside the columns of each processed interval keep the original configuration.

The translated list is separated internally. At a potential conflict with a retained lower point $`z'`$ we have $`|z-z'|<1+|v|`$ for the source $`z`$. The lower bound on $`z_y`$ and upper bound on $`z'_y`$ give
```math
 (z+w-z')_y\ge (-t-s+7p)+(s-6p)+t=p .
```
Also $`z`$ is within $`O_s(1)`$ of the cut. Thus (5) and the same positive squared-distance gain after adding $`pn`$ rule out a conflict. This includes the case where $`z'`$ is the retained original of the copy. Summing gives (7), because the processed arcs have total length $`(1-O(p)-o(1))\pi D`$ and $`p`$ is arbitrary.

For a diameter minimizer of size $`n`$ at $`D_n`$, apply (7) at $`D_n-2h`$ with $`s=h-\rho`$, $`0<\rho<h`$. Since $`M(D_n-2\rho)<n`$, letting $`\rho`$ decrease to zero after the asymptotic comparison gives
```math
 n-M(D_n-2h)\ge \pi h D_n/a-o(D_n). \tag{8}
```
Deleting points at inner depth less than $`h`$ leaves diameter at most $`D_n-2h`$. This proves the stated shallow-count consequence.
