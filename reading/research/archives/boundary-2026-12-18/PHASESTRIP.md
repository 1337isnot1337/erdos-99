> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/PHASESTRIP.md) · source SHA-256 `4f16fabbf2fabdea3ff2fca476f27bc99f21661eb6d76f95870c49872aa62070`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# Both coordinates of the lattice along widening strips

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This gives uniform matching of **all points** in certain long strips to the very same translated lattice as in [TAIL.md](TAIL.md). No stress, eventual agreement or uniform angle assumption is used. There is an exceptional set of scales. At the end we also give an estimate for the widths of exceptional regions within one scale.

## 1. Statement

Use the law of an unscaled typical wall limit $`S`$, with triangular lattice at infinity $`\mathcal L=B^{-1}(u+\Lambda)`$, in that note. For a finite slope $`s`$ fixed or measurable in the invariant data and $`A<\infty`$, let
```math
 T=2^j,\qquad
 Z_j=\{(x,y):T\le y\le 2T,\ |x-sy|\le A j\}.
```
Write
```math
 d_j=\max\left(
 \sup_{p\in S\cap Z_j}\operatorname{dist}(p,\mathcal L),
 \sup_{q\in\mathcal L\cap Z_j}\operatorname{dist}(q,S)
 \right)
```
with empty contributions zero. For every $`\epsilon>0`$, almost surely
```math
 \boxed{\qquad \sum_{\{j\ge1:\ d_j>\epsilon\}}\frac1j<\infty .\qquad} \tag{1}
```
One can use a single sample-dependent set of exceptional indices with finite reciprocal sum in the sense that along its complement $`d_j\to0`$. This follows by using the tails of (1) successively at $`\epsilon=1/n`$ with sums less than $`2^{-n}`$. The statement is simultaneous for countably many prescribed slope functions and all fixed $`A`$, by countability and increasing the widths. For a single exceptional set for the countable list, at stage $`n`$ take the union of the first $`n`$ exceptional sets with the corresponding smaller budget for each.

The errors in the unit triangles, both shape and rotation, also vanish uniformly on these strips off a set of indices of finite reciprocal sum. In particular there are arbitrarily long strings of consecutive good dyadic scales. This strengthens the single longitudinal component in [RAYS.md](RAYS.md) in two ways, the transverse component and the increasing width. That note retains the advantage of testing every sufficiently high point of a fixed-width strip for the longitudinal component when the ray is a dual direction.

## 2. Three functions on a parallelogram

We give the quantitative local argument. Take a basis $`k_1,k_2`$ in the shortest vectors of the dual triangular lattice with $`k_3=k_1+k_2`$ also shortest. Let $`v_i=B^{\mathsf T} k_i`$. Use linear coordinates $`X,Y`$ in which $`v_1,v_2`$ point along the $`Y,X`$ axes, respectively, so $`v_3`$ lies in the direction of lines of constant $`X+Y`$. For instance take the point of coordinates $`X,Y`$ to be $`Yv_1-Xv_2`$ relative to the centre. Write $`Q_r`$ for $`|X|,|Y|<r`$ about a given centre. These parallelograms have fixed shape up to rotation.

Suppose three circle-valued fields $`f,g,h`$ on $`Q_r`$ have $`fg=h`$ almost everywhere. Suppose the total variations of their directional derivatives along $`v_1,v_2,v_3`$, respectively, sum to at most $`D`$. We only need piecewise smooth fields with jumps along finitely many arcs. Assume each has small mean absolute deviation from some constant of modulus one, bounded by a fixed sufficiently small $`\eta`$. Then
```math
 \left|\frac{\operatorname{avg}_{Q_r} f}{|\operatorname{avg}_{Q_r} f|}
 -\frac{\operatorname{avg}_{Q_{r/2}}f}{|\operatorname{avg}_{Q_{r/2}}f|}\right|
 \le C D/r ,\tag{2}
```
and likewise for $`g`$.

Rescale to $`r=1`$ and abbreviate $`b=D/r`$ in the original scale. By averaging on the appropriate parallel segments and integrating the variations there are functions $`f_0(X),g_0(Y),h_0(X+Y)`$ bounded by one with sum of mean absolute errors at most $`C b`$. For piecewise smooth fields the estimate on the jumps follows by projection of each arc onto the transverse axis. On a segment its mean deviation from its average is bounded by the variation, and all segment lengths here are bounded. In particular
```math
 \iint_{[-1,1]^2}|f_0(X)g_0(Y)-h_0(X+Y)|\,dX\,dY\le C b .
```
We can assume $`b`$ small since otherwise (2) follows by enlarging $`C`$.

Choose a fixed nonnegative smooth bump $`\rho`$ supported inside $`(-1,1)`$ of integral one. Put
```math
 c=\int \rho g_0,\qquad
 F(X)=\int\rho(Y)h_0(X+Y)\,dY/c,\qquad
 \lambda=-\int\rho' g_0/c .
```
Then $`|c|\ge 1/2`$ and $`|\lambda|\le C(\eta+b)`$ by the mean deviation hypothesis. Integration by parts in the convolution and the last display give
```math
 \|F-f_0\|_1+\|F'-\lambda f_0\|_1\le C b.
```
Integrating the derivative of $`e^{-\lambda X}F(X)`$ shows that $`f_0`$ is within $`C b`$ in $`L^1`$ of $`F(0)e^{\lambda X}`$. The modulus of $`f_0`$ is within $`C b`$ in $`L^1`$ of one, since $`f`$ has modulus one. Thus $`||F(0)|-1|+|\operatorname{Re}\lambda|\le C b`$. For instance compare the moduli at one point of each outer quarter where the modulus error is at most $`C' b`$, then take logarithms. We obtain a unit constant $`\zeta`$ and a real $`\omega`$, $`|\omega|\le1`$, such that $`f`$ is within $`C b`$ in mean of $`\zeta e^{\mathrm i\omega X}`$. The normalized averages of this last expression on both concentric parallelograms are exactly $`\zeta`$, with moduli bounded below before normalization. This proves (2). Interchange the first two functions to handle $`g`$.

## 3. Controlling the cost of exceptions

In the following let $`|s|\le S_0`$ by invariant restriction. Work on the original triangulation. Use the piecewise constant angles $`\theta`$ of the rays note and the mass $`e_U`$ of side excesses of each Delaunay triangle $`U`$. The three phase functions are
```math
 \psi_i(x)=\chi(\theta_U)\exp(2\pi\mathrm i\, k_i\cdot(Bx-F_U(x)))\qquad(x\in U)
```
where the affine charts and choice of branches are those of the rays note. Fix the small $`t_0`$ there and let $`G`$ be the set of centres good for its inequality (4), using $`k_1`$ and its prescribed tolerance. Define a stationary measure on the plane above height 8 by
```math
 \nu=\sum_U e_U\delta_{b_U}
       +\mathbf 1_{\{x\in G,\ |\theta(x)|\le t_0\}}\theta(x)^2\,dx ,
```
where $`b_U`$ is the barycentre and the first summand too is restricted to this region of heights. Its mean total mass above a unit length of wall is finite by (2) of the tail note and §4 of the rays note.

For heights $`[T,2T]`$, centres with $`|x|\le(S_0+2)3T`$ and $`1\le r\le cT`$, choose $`c>0`$ small so $`Q_r`$ and its immediate neighbours stay well inside the height band $`[T/2,3T]`$. Use $`\nu_j`$ for $`\nu`$ restricted to $`T/8\le y\le 8T`$. For all sufficiently large $`j`$, a point $`z`$ in the slightly enlarged slab under consideration which satisfies
```math
 \sum_{|b_U-z|\le l}e_U\le\delta l\qquad(1\le l\le 2T) \tag{3}
```
belongs to $`G`$ and has all incident triangles at angles $`|\theta|<t_0`$. Here $`\delta>0`$ can be chosen sufficiently small for the sample, and incident includes the triangle containing an interior point. When using (3) on points of this slab we may restrict the mass to $`\nu_j`$'s band, with the same conclusion.

Indeed a failing sequence with $`\delta\to0`$ would have the small-mass comparison on all disks from unit radius up to one quarter of the centre height. Every triangle meeting one of these disks has barycentre within two further units. At the largest radius apply the macroscopic overlap comparison in §2 of the tail note. Telescoping down the radii gives disk rotations within $`o(1/r')`$ of $`B`$ modulo symmetry for each radius $`r'`$ in the tested range, uniformly. As in §2 of the rays note this gives mean phase deviation $`o(1)`$ on each such disk for all three phases and angles tending to zero at the centre. The same argument also applies directly to any sequence on which the left side of (3) divided by $`l`$ tends uniformly to zero. All the statements use a fixed enlargement of the macroscopic rectangle in the tail note.


Consider now a sequence of centres $`z`$ at heights $`[T,2T]`$, with the indicated horizontal bound, along which
```math
 \sup_{1\le l\le 10T}\nu_j(B(z,l))/l\to0 . \tag{4}
```
Enlarge open balls slightly for atoms on their boundary. We claim that on $`Q_r`$ about such centres the cost $`D`$ for (2), after modifying the functions, is at most
```math
 C_\delta \nu_j(B(z,C r)),\qquad 1\le r\le cT .\tag{5}
```
The mean changes of the functions cost at most the same bound divided by $`r`$. Here $`C`$ in the radius depends only on the shape and can be chosen before decreasing $`c`$.

To verify this, for every point in $`Q_r`$ failing (3) in the restricted band take a witnessing ball. Each radius is $`O(r)`$, because a larger radius would give at least $`\delta`$ times its radius in a ball about $`z`$ of at most twice that radius, contradicting (4) for sufficiently large $`j`$. Select disjoint balls whose fivefold enlargements cover all the failures. There are finitely many since radii are at least one. One can use open witnessing balls by increasing the radii by an arbitrarily small factor, and select greedily with radii at least half the supremum of the remaining radii. The sum of selected radii is at most $`C\delta^{-1}\nu_j(B(z,Cr))`$. On the union of the fivefold enlargements put all three functions equal to one. The new jump costs on the boundary are at most a constant times this sum. The total area of the changes is at most the sum times $`C r`$.

Elsewhere the three phases have modulus one and satisfy the product identity. Each directional derivative in §2 is bounded inside the triangles by $`C(e_U+\theta_U^2)`$, by (3) of the rays note and $`1-\cos\theta\le\theta^2/2`$. Edge jumps are bounded by the sum of the two side errors times a fixed constant. The area, perimeter and number of sides of each triangle are bounded and all triangle contributions occur within the enlarged ball, proving (5).

For the sequence in (4) each of the original phases has mean deviation $`o(1)`$ from a unit constant on every $`Q_r`$ under consideration, by the same comparison as after (3) on an enclosing disk. So do the modified phases by (4)–(5). Returning to the original functions in (2) by the triangle inequality, we obtain
```math
 \big|\widehat\psi_i(z,r)-\widehat\psi_i(z,r/2)\big|
 \le C_\delta \nu_j(B(z,Cr))/r,\qquad i=1,2,\quad 2\le r\le cT , \tag{6}
```
where the hat means the normalized mean on $`Q_r`$. In this argument a change to the field for the proof at radius $`r`$ need not agree with a change for the proof at $`r/2`$.

## 4. Summation and identification of the lattice

Set
```math
 B_j^*=\sum_{d=0}^{j+5}2^{-d}\nu_j\{(x,y):|x-sy|\le A j+10+C_1 2^d\},
```
using a constant $`C_1`$ large enough for all the enlarged balls in (4)–(6) and the width of $`Q_1`$, depending on $`S_0`$. Write $`m_j`$ for the mean mass of $`\nu_j`$ over one unit of horizontal projection. Horizontal integer stationarity and bounded overlap of the slabs give
```math
 \sum m_j<\infty,\qquad
 \mathbb E B_j^*\le C_{A,S_0}(1+j)m_j,\qquad
 \sum_{j\ge1} B_j^*/j<\infty\quad\text{almost surely}. \tag{7}
```
For the second assertion project by $`x-sy`$, sum over integer translates of a half-open unit interval and exchange the origin and target cells by stationarity as in §2 of the rays note. The slope is unchanged by this exchange. Thus the expected mass over a unit interval after projection is $`m_j`$. The estimate follows by summing the geometric part and the constant per scale.

Along any sequence with $`B_j^*\to0`$, (4) holds simultaneously for all the centres of $`Z_j`$. At a dyadic radius comparable to $`cT`$ the normalized means in (6) converge uniformly to $`\exp(2\pi\mathrm i k_i\cdot u)`$ by the area statement (3) and phase identification of the tail note. Summing (6) down to radius one costs $`O_\delta(B_j^*)`$. On every fixed-size neighbourhood of a centre the total shape errors and the maximum angles tend to zero by (4) and the argument of §3. The phase functions therefore have oscillation $`o(1)`$ there, using their derivatives, edge jumps and bounded number of triangles. The two phases at the centres converge uniformly to the two indicated values, also on any fixed enlargement of the strips by increasing the constant 10 in $`B_j^*`$ if needed.

Since $`k_1,k_2`$ are a dual basis, at every vertex $`p`$ this says $`Bp\to u`$ modulo $`\Lambda`$, uniformly on the strips. For the reverse matching take a lattice point $`q`$ as centre, and any triangle containing it. The value $`F_U(q)`$ then approaches $`\Lambda`$ since $`Bq-u`$ is in $`\Lambda`$. A unit reference triangle has no lattice points besides its vertices. By compactness modulo the lattice the mapped point is close to a vertex, and the inverses of the affine charts have uniformly bounded derivatives. Hence a site of $`S`$ approaches $`q`$. This proves $`d_j\to0`$ along the chosen sequence. By (7) the set of scales exceeding any error threshold has finite reciprocal sum, since on that set $`B_j^*`$ is bounded away from zero except at finitely many indices. This proves (1).

## 5. Widths and the loss of a logarithm

The same comparison gives a pathwise estimate at each scale. For all sufficiently large $`j`$ let $`E_j`$ be all centres of $`|x|\le S_0 T,\ T\le y\le2T`$ where either matching error, tested for a site at the centre, exceeds a fixed $`\epsilon`$. With $`s`$ bounded as before and $`W\ge 0`$, the length of the $`W`$-neighbourhood of the projection of $`E_j`$ by $`x-sy`$ is at most
```math
 C_{\epsilon,S_0,\text{sample}}(1+j+W)
 \,\nu_j\big\{|x|\le C_{S_0}T\big\}. \tag{8}
```
Indeed at each such centre $`z`$ the sum of $`2^{-d}\nu_j(B(z,C2^d))`$ through $`j+5`$ is bounded below by a fixed positive number, or a failing sequence gives the argument of §4 directly at those centres. The radii may use a smaller fixed enlargement at the top so that the largest needed radius is $`10T`$ up to a factor two. Use only the indicated horizontal box. On each projected position within $`W`$ of such a centre we have the same lower bound using projected intervals of radii $`W+C'2^d`$. Integrate in the projected position to obtain (8).

If $`\sum j m_j<\infty`$ in (7) then $`B_j^*\to0`$ almost surely with no exceptions, so (1) can be replaced by $`d_j\to0`$. The general finite mean mass gives only $`\sum m_j<\infty`$. The logarithmic factor $`j`$ comes from summing the normalized differences of means. No general pointwise equality with the lattice is claimed at any finite height.
