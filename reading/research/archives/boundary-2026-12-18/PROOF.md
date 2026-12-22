> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/PROOF.md) · source SHA-256 `e8433e68a351f4ba338ee3050dfa25c84556fcbcff236a47f41092de9cf35ea5`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# What curvature forces in a putative counterexample to Erdős 99

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

In this note a packing is a finite planar set with mutual distances at least 1. Its diameter is the greatest of its distances. Let $`D_n`$ be the least possible diameter at cardinality $`n`$. The question concerns every minimizer for all sufficiently large $`n`$.

## The case under study

Let $`p_i`$, indexed cyclically modulo $`k`$, be the counterclockwise vertices of a convex polygon with unit sides and positive turns $`\delta_i`$. Write $`P=\{p_i\}`$, $`K=\operatorname{conv}P`$, $`a=\sqrt3/2`$, and let $`J`$ be counterclockwise rotation through $`\pi/2`$. Write $`e_i=p_{i+1}-p_i`$, $`n_i=Je_i`$. Let $`P\cup Y`$ be a packing, with $`Y\subset\operatorname{int}K`$ and every distance involving $`Y`$ strictly greater than 1. Take sequences with $`k\to\infty`$ and $`\max\delta_i=o(1)`$. A polygon as in Theorem 7.1 at https://github.com/Bruhder101/erdos-99-partial-results/blob/535ca0edd22863b16845c8fc3262f4f07e564506/papers/erdos99.tex or Theorem 1 at https://doi.org/10.5281/zenodo.25114621 is the intended application. Those reductions are outside the proofs here.

Write $`p_i^*=p_{i-1}+p_{i+1}-p_i`$. An interior point blocking $`i`$ means one strictly less than 1 from $`p_i^*`$. The reflection test is used in recent work, for example https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/essential-blockers.md. The first estimate uses an arbitrary choice of one blocker for each $`i`$. The second does not need the blocking test.

For clarity, in the intended application the hulls after division by diameter and translation tend to a disk of radius $`1/2`$. The same holds for every globally minimizing sequence of this form by the lattice average, Oler's inequality and isodiametric stability. In detail, averaging translates of the unit triangular lattice in open disks of radii tending to $`D_n/2`$ from below gives $`n-1\ge\pi D_n^2/(4a)`$. Oler gives $`n\le |K|/a+\operatorname{per}(K)/2+1`$, with perimeter at most $`\pi D_n`$. Thus the normalized areas tend to $`\pi/4`$, and compactness and equality in the isodiametric inequality imply the disk limit. Here $`|K|`$ is area. In particular all supporting outer normals approach the corresponding radial unit vectors uniformly. In any bounded neighborhood of a vertex, all nearby vertices are at bounded cyclic distance from it. Indeed the short polar arc has angular length $`O(1/D_n)`$, and edges there are uniformly nearly tangent, with positive projection tending to 1 on the initial tangent. Every bounded number of consecutive edges therefore tends locally to a straight unit chain.

In this setting global optimality gives a blocker at every vertex. Otherwise replace $`p_i`$ by $`p_i^*`$. This point lies across the chord from $`p_i`$. It is the midpoint of the two neighbors plus a further inward step of length $`\sin(\delta_i/2)`$ along the inward bisector. It lies strictly inside $`K`$ since nearby supports strictly improve and all other supports have slack. More explicitly, a violating sequence of unit support normals would converge to the outer radial normal at the limiting vertex, whose scalar product with the unit direction of motion is $`-1`$. Distances to the two neighbors equal one and those to the other vertices exceed one by the local straight-chain estimate. Any equality to an interior point can be opened as follows. Such a point lies at inward depth at least $`a`$ from each supporting line, since any point on a side at fractional position $`t`$ has squared distance at least $`1-t(1-t)`$ from it. Translate the entire interior group a sufficiently small amount along the inward bisector. All equalities to $`p_i^*`$ open, and all other original strict constraints persist. Now move the reflected vertex a little further inward, opening both side distances. Only the old path of side contacts remains.

At an endpoint of this path move a small distance perpendicular to its only remaining unit edge, choosing the inward direction. The squared distance to its neighbor increases by the squared step. For large polygons this direction points strictly inward through both incident supporting lines. Indeed it approaches the inward radial vector and both incident outward normals approach the opposite direction. Each such step stays in $`K`$, preserving every already strict lower bound by finiteness. Repeat from the remaining path endpoints. All distances now exceed 1, so a small common contraction gives diameter strictly smaller than $`D_n`$ at the original cardinality. This is impossible.

## A curvature identity for a complete nearly triangular first row

Suppose there is one distinct point $`x_i\in Y`$ near the inward equilateral completion of each side. Precisely, write
```math
 x_i=p_i+(1/2+t_i)e_i+(a+d_i)n_i,\qquad
 \eta=\max_i(\delta_i+|t_i|+|d_i|)=o(1).
```
This is an extra hypothesis. We will also give a version which counts missing positions. Each $`d_i>0`$ by strict separation and projection to the nearer endpoint. All blockers of vertex $`i`$ are among $`x_{i-1},x_i`$. Indeed in a flat limit a blocker has coordinates $`(u,\sqrt{1-u^2})`$ with $`|u|\le1/2`$ in the frame centered at $`p_i`$ with first coordinate tangential and second inward. This follows from the depth bound and $`|p_i^*-p_i|=o(1)`$. One of $`(\pm1/2,a)`$ is within $`\sqrt{1/4+(1-a)^2}<1`$, which forces identity with that point's label.

Assign one of these blockers to each vertex. Let $`U`$ be the indices of the row points used by no assignment. Then no two members of $`U`$ are adjacent, and $`|U|`$ equals the number of times two vertices choose a common blocker. Put $`g_i=|x_i-x_{i-1}|-1`$. The following balance holds uniformly in all choices, with absolute implicit constants.
```math
 \boxed{\displaystyle
 \sum_{j\in U} d_j^2=(1+O(\eta))\left(2\pi a+\sum_i g_i\right).} \tag{1}
```
In particular, if $`m=\max_i d_i`$, at least $`(2\pi a-o(1))/m^2`$ sides have a common chosen blocker. Since $`|U|\le k/2`$,
```math
 m\sqrt{k}\ \ge\ \sqrt{4\pi a}-o(1).
```
If $`k\sim\pi D_n`$, this gives $`m\sqrt{D_n}\ge 2\sqrt a-o(1)`$. Near equality forces $`|U|/k\to1/2`$, $`\sum_i g_i=o(1)`$, and all but $`o(k)`$ unused sites have $`d_j=(1-o(1))m`$ in the sense of convergence in proportion.

### Proof

Write $`\Delta t_i=t_i-t_{i-1}`$ and likewise for $`d`$. In the frame tangent to the angular bisector at $`p_i`$ and pointing inward in the second coordinate, the two components of $`x_i-x_{i-1}`$ are exactly
```math
 A_i=c_i(1+\Delta t_i)-s_i(2a+d_i+d_{i-1}),\qquad
 B_i=c_i\Delta d_i+s_i(t_i+t_{i-1}),
```
where $`c_i=\cos(\delta_i/2)`$ and $`s_i=\sin(\delta_i/2)`$. Since $`A_i=1+O(\eta)`$, subtract $`A_i`$ from $`1+g_i`$ by rationalizing. This gives
```math
 \Delta t_i=a\delta_i+g_i-\tfrac12(\Delta d_i)^2
       +O\big(\eta(\delta_i+(\Delta d_i)^2)\big). \tag{2}
```
Set $`B=2\pi a+\sum g_i`$. Summing around the polygon, followed by summing absolute values, yields
```math
 \tfrac12\sum(\Delta d_i)^2=(1+O(\eta))B,\qquad
 \sum|\Delta t_i|=O(B). \tag{3}
```

At every used site $`i`$ one has
```math
 d_i=\sqrt{1-(1/2-|t_i|)^2}-a+O(\delta_i+\delta_{i+1}). \tag{4}
```
Indeed the nearest endpoint is at distance greater than one and at most $`1+\max(\delta_i,\delta_{i+1})`$ by the blocking test. The square root in (4) is uniformly Lipschitz in the indicated range. Thus edges with both ends used contribute only $`O(\eta B)`$ to $`\sum(\Delta d_i)^2`$, by (3) and $`|\Delta d_i|\le 2\eta`$.

For $`j\in U`$, $`x_{j-1}`$ blocks vertex $`j`$ and $`x_{j+1}`$ blocks vertex $`j+1`$. Squaring their distances to the original vertices and applying the triangle inequality gives
```math
 2a(d_{j-1}+d_{j+1})\le
 t_{j-1}-t_{j+1}+O(\delta_j+\delta_{j+1}).
```
The sum of these adjacent depths over $`U`$ is $`O(B)`$ by (3). Hence the sum of $`(\Delta d_i)^2`$ for the two edges at each unused site is, in total, $`2\sum_{j\in U}d_j^2+O(\eta B)`$. Each edge is counted at most once. Equation (3) now proves (1).

## A sharp bound with arbitrary missing positions

Only separation, unit sides and the small-turn condition are needed in this section. Interior distances are allowed to equal one. Put $`\kappa=\min_i\delta_i`$. For each side measure the smallest tolerance at which it is part of an almost equilateral triangle with an interior point,
```math
 F_i=\min_{y\in Y}\big(\max\{|y-p_i|,|y-p_{i+1}|\}-1\big).
```
An empty minimum is infinity. For a second measure let $`H_i`$ be the minimum of $`(y-p_i)\cdot n_i-a`$ over $`y\in Y`$ projecting to the closed side. Both quantities are nonnegative. The two minima can use different points.

**Theorem.** For either row of the table, uniformly on intervals $`I`$ of consecutive indices,
```math
 \sum_{i\in I}\min(C_i,10\kappa^{1/3})
 \ \ge\ (L_b-o(1))|I|\kappa^{2/3}-O(\kappa^{1/3}),\qquad
 L_b=\left(\frac{27a^2}{16b}\right)^{1/3}. \tag{5}
```
The final error can be omitted for a whole cycle.

| $`C_i`$ | $`b`$ |
|---|---|
| $`H_i`$ | $`2a`$ |
| $`F_i/a`$ | $`a`$ |

Both leading coefficients for a whole cycle are sharp, even for strict interiors blocking every reflection of a regular odd polygon. The examples below make no claim of global optimality.

If each vertex belongs to a diametral pair at distance $`D`$, its two unit steps to its neighbors project by at least $`1/(2D)`$ toward its mate, by squaring the diameter bound. Consequently $`\kappa\ge2\arcsin(1/(2D))\ge1/D`$. For $`k\sim\pi D`$, (5) gives a lower bound of order $`D^{1/3}`$ on the total tolerance $`\sum F_i`$. Moreover for some absolute $`c>0`$ there are at least $`cD^{2/3}`$ sides with $`F_i\ge cD^{-2/3}`$. Indeed the truncated sum is at most $`k\lambda\kappa^{2/3}+10N\kappa^{1/3}`$ if only $`N`$ indices have $`C_i>\lambda\kappa^{2/3}`$. Use $`\lambda=L_b/2`$.

### Proof of (5)

Set $`\epsilon=\kappa^{1/5}+\max\delta_i=o(1)`$. At a good index $`i`$, meaning $`C_i\le\epsilon`$, choose a minimizing point and write it as $`x_i`$ in the first-row coordinates above. In the $`F`$ case the projection is on the side for small $`\epsilon`$, since subtracting the two endpoint squared distances gives $`2t_i=O(\epsilon)`$. In the $`H`$ case projecting to the side is part of the definition. In either case $`d_i\ge0`$ and strict or weak separation gives
```math
 |t_i|-t_i^2\le 2a d_i+d_i^2 .
```
As $`|t_i|\le1/2`$, we have $`|t_i|\le(2a+O(\epsilon))d_i`$ and $`d_i=O(\epsilon)`$. In the $`F`$ case use in addition
```math
 F_i(2+F_i)=2a d_i+|t_i|+d_i^2+t_i^2\ge 2|t_i|.
```
It follows in both cases that
```math
 d_i\le (1+O(\epsilon))C_i,\qquad |t_i|\le (b+O(\epsilon)) C_i. \tag{6}
```

Adjacent good indices use distinct points since the two inward equilateral completions are $`1+o(1)`$ apart. Use the components $`A_{i+1},B_{i+1}`$ above. Since $`A_{i+1}>0`$ and $`A_{i+1}^2+B_{i+1}^2\ge1`$, we have $`A_{i+1}\ge 1-B_{i+1}^2/(1+A_{i+1})`$. Also
```math
 B_{i+1}^2\le (1+O(\epsilon))(d_i^2+d_{i+1}^2),
```
using $`d_i,d_{i+1}\ge0`$ in the difference squared and (6) or the bound on $`|t_i|`$ in terms of $`d_i`$. As $`2a\tan(\delta_{i+1}/2)\ge a\kappa`$, we obtain, for a fixed absolute $`K_0`$ sufficiently large and $`Q=1+K_0\epsilon`$,
```math
 t_{i+1}-t_i\ge a\kappa-\tfrac Q2(d_i^2+d_{i+1}^2).
```
Thus the corrected variable $`r_i=t_i+Qd_i^2/2`$ satisfies
```math
 r_{i+1}\ge r_i+a\kappa-Qd_i^2,\qquad |r_i|\le (b+O(\epsilon))C_i. \tag{7}
```

Let $`\xi=L_b\kappa^{2/3}`$ and use the increasing function
```math
 V(x)=\frac1{a\kappa}\int_{-\infty}^x(\xi-|s|/b)_+\,ds .
```
Its oscillation is $`b\xi^2/(a\kappa)<4\kappa^{1/3}`$. It satisfies
```math
 V(x+z)-V(x)\le\sqrt z\quad(z\ge0). \tag{8}
```
To check this, center the interval of length $`z`$ at 0 to maximize the integral. For $`0<z\le2b\xi`$ the ratio to $`\sqrt z`$ is then $`\sqrt z(\xi-z/(4b))/(a\kappa)`$, maximized at $`z=4b\xi/3`$ with value 1. For greater lengths the integral is constant and the ratio decreases.

On each good-to-good step,
```math
 V(r_{i+1})-V(r_i)\ge \xi-(1+o(1))C_i-O(\kappa). \tag{9}
```
Indeed if $`d_i\le\kappa^{1/2}`$, first add $`a\kappa`$ to $`r_i`$, gaining at least $`\xi-|r_i|/b-O(\kappa)`$ by direct integration. Subtracting $`Qd_i^2`$ costs at most $`Qd_i^2\xi/(a\kappa)=O(\kappa^{1/6})d_i`$. Use (6) and (7). If $`d_i>\kappa^{1/2}`$, drop the favorable $`a\kappa`$ and use (8) to bound the loss by $`\sqrt Qd_i`$. Now $`\xi=o(d_i)`$, so (9) still holds.

First use (9) only when $`C_i<10\kappa^{1/3}`$, where no truncation is needed. For a good-to-good step with larger $`C_i`$, (9) holds with the truncated cost by the oscillation bound. Summing on a run of good sites loses at most $`4\kappa^{1/3}+\xi`$ including the last site without a step. Every bad index pays $`10\kappa^{1/3}`$ after truncation for small $`\kappa`$, enough for its own contribution and the loss of one run. On an interval, at most one run is left unpaid. On a cycle with no bad indices all steps telescope. This proves (5).

### Sharpness under the local hypotheses

Fix one of the two choices of $`b`$. Take regular odd $`k`$-gons of unit side, $`\kappa=2\pi/k`$. Let
```math
 z=(4b^2/a)^{1/3},\qquad M=z\kappa^{-1/3},\qquad \rho=\kappa^{1/5}.
```
Place marks on the cyclic index set with consecutive gaps $`m=M+O(1)`$ measured in steps. For instance round $`k/M`$ to the nearest integer and distribute the gaps as evenly as possible. Let $`m_*`$ be the largest gap. At a mark set
```math
 t_i=0,\qquad d_i=(1+\rho)\sqrt{a\kappa m_*}.
```
At the $`j`$-th intervening position of a gap of length $`m`$, $`1\le j<m`$, set
```math
 t_i=(a+\rho)\kappa(j-m/2),\qquad
 d_i=\sqrt{(1+\kappa^2)^2-(1/2-|t_i|)^2}-a .
```
Use these data for the point $`x_i`$ near each inward equilateral completion. Every intervening point has $`d_i=O(\kappa^{2/3})`$ and distance $`1+\kappa^2`$ to its nearer endpoint. All distances to the other vertices are strictly larger than one as well. To check nonlocal pairs, these points are at bounded distance from their associated vertices and their polar offsets are $`\kappa(1/2+o(1))`$. A bounded chord on the regular polygon spans only boundedly many edges. Passing to the local straight chain shows that a nonincident vertex is at distance at least $`\sqrt3-o(1)`$ and nonconsecutive row points are at distance at least $`2-o(1)`$. All the points lie inside, as their radii are below the inradius by $`a+o(1)`$.

For consecutive intervening positions, $`A_i=1+\rho\kappa+O(\kappa^{5/3})>1`$. At either side of a mark the squared row distance minus one is
```math
 -(a+\rho)\kappa m+(1+\rho)^2a\kappa m_*+O(\kappa)
 \ \ge\ (2a-1)\rho\kappa m_*+O(\kappa)>0 ,
```
using the exact formulas for $`A_i,B_i`$. Thus the entire interior is strict.

The vector $`p_i^*-p_i`$ has length $`2\sin(\kappa/2)`$ and inward direction. For either incident intervening point, reflecting the vertex decreases the squared distance by $`(2a+o(1))\kappa`$. This blocks every endpoint on the nearer side of such a point. The only issue is where the offsets change sign. For an even gap there is an intervening point with $`t_i=0`$ and it blocks both endpoints. For an odd gap the two central offsets have magnitude $`(a+\rho)\kappa/2`$ and even the farther squared endpoint distance exceeds one by only $`(a+o(1))\kappa`$. Thus every vertex is blocked.

At intervening positions the chosen point gives $`C_i\le |t_i|/b+O(t_i^2+\kappa^2)`$, and at each mark it gives $`C_i\le (1+o(1))\sqrt{a\kappa M}`$. As $`\sum_{j=1}^{m-1}|j-m/2|=m^2/4+O(m)`$, the average of $`C_i`$ is at most
```math
 \left(\frac{az}{4b}+\sqrt{\frac a z}+o(1)\right)\kappa^{2/3}
 =(L_b+o(1))\kappa^{2/3}.
```
This proves sharpness by (5).

One may add a strict triangular lattice of spacing $`1+\kappa^2`$ in the concentric disk of radius $`R-3`$, where $`R`$ is the circumradius. The gap in radii exceeds one. By averaging translates the total population can reach $`\pi D^2/(4a)-O(D)`$, where $`D=2R\cos(\pi/(2k))`$. This retains (5) and its sharpness, since adding points can only decrease its left side. These examples fail global optimality. Indeed their population, even with an arbitrary interior confined to the indicated disk in addition to the two rows, satisfies by Oler
```math
 n\le 2k+\pi(R-3)^2/a+\pi(R-3)+1
 =\pi D^2/(4a)+(5-6/a)\pi R+O(1).
```
The linear coefficient is strictly negative and a translated triangular lattice in a slightly smaller open disk wins.
