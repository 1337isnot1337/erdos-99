> Generated reading edition · [exact source](../../../../research/archives/boundary-2026-12-18/BOUND.md) · source SHA-256 `76789c6684fc25177d8a4becdebdf6b639ec8c4fbb3a6b7a00f30b0aa8661c6f`.
> [Current theorem state](../../../docs/STATE.md) controls lifecycle and scope; historical claims retain their recorded status.

# A perimeter estimate for packings with a unit-sided convex hull

> [December boundary notes](README.md) · Unreviewed research. See the assumptions and open steps in each section.

This is a computer-assisted partial result. The coefficient is insufficient for the comparison with known constructions.

Let $`n`$ points in the plane have mutual distances at least 1, diameter $`D`$, and convex hull $`K`$ with $`k`$ sides all of length 1. Write $`a=\sqrt3/2`$. I obtain
```math
 n\le \frac{\pi D^2}{4a}+
 \left(\frac12-\frac{0.12385490}{1.011a}\right) k+O(1).
 \tag{1}
```
The perimeter coefficient is $`0.3585407322`$ to within $`10^{-10}`$. In particular one may use $`0.359`$. There is no assumption on the contacts in the interior.

The approach builds on the two harmonics in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/ring-mixture.md and the proof in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/ring-bound.md. The two-harmonic estimate there gives $`0.3899036\ldots`$. I keep the signs when combining harmonics on each triangle and pair the orders $`l-1,l+1`$ to give an exact differential for each $`l`$. The weights have a singular derivative at the origin. A local replacement estimate as in https://github.com/Mikarmk/erdos-99-one-third-bound/blob/c02217a1aeef8d8ccfd413c21681e8090a812a09/notes/adaptive-cuts.md §1 controls the error. The arguments needed from those drafts are included here.

## 1. Local inequality

For a triangle of circumradius at most 1 with squared side lengths $`x\le y\le z`$, all at least 1, set
```math
 H=4xy-(x+y-z)^2=16|T|^2,\qquad E_T=|T|-\sqrt3/4.
```
The following slightly larger polytope suffices,
```math
 1\le x\le y\le z\le4,\qquad z\le x+y+1. \tag{2}
```
Indeed the sine rule gives $`z\le4`$. If the largest angle $`\gamma`$ is obtuse and $`R_T`$ is the circumradius, then
$`x+y\ge 8R_T^2\sin^2((\pi-\gamma)/2)`$ by $`\sin^2 A+\sin^2 B=1-\cos(A+B)\cos(A-B)`$. Thus
$`z-x-y\le-4R_T^2\cos\gamma(1+\cos\gamma)\le1`$.
For a nonobtuse angle the result is immediate. On (2) one has $`|x+y-z|\le x`$ and $`H\ge 3xy\ge3`$, with $`H=3`$ only at $`(1,1,1)`$ and $`(1,1,3)`$.

Take $`m=1,3,\ldots,19`$. The seven integers in row $`(m+1)/2`$ of the array named coeff in [verify_bound.cpp](../../../../research/archives/boundary-2026-12-18/verify_bound.cpp), each divided by $`10^8`$, are $`c_{m0},\ldots,c_{m6}`$. Put $`s_m=-1`$ for $`m=5,7,17,19`$ and $`+1`$ otherwise. For Chebyshev polynomials $`T_j(\cos u)=\cos(ju)`$ set
```math
 p_m(X)=c_{m0}\left(1+(s_m-1)\frac{X-1}{2}\right)
 +(X-1)(X-3)\sum_{j=0}^{5}c_{m,j+1}T_j\left(\frac{2X-5}3\right),
 \qquad A_m(X)=\sqrt X\,p_m(X).
```
For a complex directed side $`v`$ set $`F_m(v)=A_m(|v|^2)(v/|v|)^m`$. Write $`S_m(T)=\sum_{\partial T}F_m(v)`$ in traversal order. The local inequality proved by the checker below is
```math
 \left|\operatorname{Re}\sum_m e^{imt} S_m(T)\right|
 \le C E_T \quad(t\in\mathbb R),\qquad C=1011/1000. \tag{3}
```
For $`(1,1,1)`$ each $`S_m`$ vanishes since $`c_{m0}=0`$ for multiples of 3. For $`(1,1,3)`$ take the two unit sides in directions $`\pm\pi/6`$ and the long one pointing left. Then $`2\cos(m\pi/6)c_{m0}=\sqrt3 s_m c_{m0}`$, again giving zero. Our boundary constants are
```math
 a_l=c_{l-1,0},\quad b_l=c_{l+1,0},\quad
 l(a_l-b_l)=(1+\eta)(a_l+b_l),\qquad l=6,12,18,\quad \eta=1/5,
```
```math
 S=\sum_l(a_l+b_l)=12385490/10^8,\qquad c_{1,0}=0. \tag{4}
```
Here $`c_{1,0}`$ denotes the zeroth coefficient of $`p_1`$. These equalities are checked with integers.

## 2. Excess and local replacement

It suffices to consider $`D`$ large, $`n\ge\pi D^2/(4a)`$. Maximize cardinality inside $`K`$ with the vertices fixed. The original cardinality can only increase. Retain $`n`$ for the resulting count. No other point can be on the boundary. A Delaunay triangulation has all circumradii at most 1. For a circumcentre in $`K`$ this follows from maximality. If the centre is outside $`K`$, project it to $`q\in\partial K`$. A vertex projection gives a unique nearest site. An edge-interior projection gives a vertex at squared distance at most the squared projection distance plus $`1/4`$. By the projection inequality three nearest sites would all be in the radius-$`1/2`$ disk around $`q`$, impossible.

Use $`R=D/2`$, $`\Delta=\pi R^2-|K|`$ and $`E=\sum_T E_T`$. Euler's formula gives $`2n-k-2`$ triangles, whence
```math
 n=\pi R^2/a+k/2+1-(E+\Delta)/a,\qquad 0\le E+\Delta=O(D). \tag{5}
```
Here $`\Delta\ge0`$ by isodiametry and $`k\le\pi D`$ by integrating widths.

Write $`e_T=\sum_{\partial T}(|v|-1)`$. Near $`(1,1,1)`$ the partial derivatives of area in the three lengths are strictly positive, so $`e_T=O(E_T)`$. Near $`(1,1,3)`$ the long side is interior and its Delaunay neighbour has excess bounded below by a positive constant. Otherwise by compactness both limiting angles opposite that side would be $`120^\circ`$, contrary to their sum being at most $`180^\circ`$. Each neighbour is counted at most three times. Away from those two neighbourhoods $`E_T`$ has a positive minimum. Consequently $`\sum_T e_T=O(D)`$.

We also need $`\sum_{T:T\cap Q\ne\varnothing} e_T=O(L)`$ for a square $`Q`$ of side $`L\ge1`$ well inside $`K`$, say at distance at least 10 from its boundary. The number of points in $`Q`$ is at least $`|Q|/a-O(L)`$. Indeed, remove them and insert a translated triangular lattice in the square inset by 1. Averaging translations gives this lower bound and maximality applies. Only $`O(L)`$ points are within distance 2 of the square boundary, by disjoint radius-$`1/2`$ disks. Angles around points of $`Q`$ farther than 2 from its boundary sum to $`2\pi`$ per point in triangles contained in $`Q`$. There are therefore at least $`2|Q|/a-O(L)`$ such triangles and the total excess for all contained triangles is $`O(L)`$. Only $`O(L)`$ more triangles meet the square boundary by the diameter bound 2 and area lower bound $`a/2`$. Pairing across long edges as above, with the same $`O(L)`$ allowance at the boundary, proves the assertion.

## 3. Passing from one triangle to the polygon

Translate so the first harmonic of the support function $`s`$ vanishes. With $`\bar s=k/(2\pi)\le R`$, the area identity for support functions and the Fourier inequality after removal of frequencies 0 and 1 give
```math
 2|K|=\int_0^{2\pi}(s^2-(s')^2),\qquad
 \int_0^{2\pi}(s-\bar s)^2\le \tfrac14\int_0^{2\pi}(s')^2.
```
For a polygon the first identity follows by integrating against $`s+s''`$, which has point masses equal to the edge lengths at the outer normals. Thus $`2\Delta\ge2\pi(R^2-\bar s^2)+\frac34\int(s')^2`$. In particular $`s=R+O(\sqrt\Delta)`$ uniformly by Cauchy–Schwarz. The concentric disks of radii $`R\pm O(\sqrt\Delta)`$ bracket $`K`$.

Identify the plane with $`\mathbb C`$. At $`z=Rr e^{i\phi}`$ put $`\theta=\phi+\pi/2`$, $`W_m(z)=r^\eta e^{-im\theta}`$ with $`W_m(0)=0`$. To the edge from $`p`$ to $`p+v`$ assign
```math
 I(p,v)=\operatorname{Re}\sum_m F_m(v)\int_0^1 W_m(p+uv)\,du .
```
This is antisymmetric under reversal. Fix one oriented edge angle $`\alpha_0`$ on $`T`$. For each $`m=l\pm 1`$ replace $`F_m(v)`$ by
```math
 L_{l-1}(v)=a_l e^{il\alpha_0}\overline v,\qquad
 L_{l+1}(v)=b_l e^{il\alpha_0} v.
```
For the other orders use $`L_m=0`$. On all three edges $`F_m(v)-L_m(v)=O(e_T)`$, since near the equilateral shape each direction differs from $`\alpha_0`$ modulo $`\pi/3`$ by $`O(e_T)`$, and away from it $`e_T`$ is bounded below. All $`L_m`$ are real-linear.

Their sum with the variable weights integrates exactly to zero around $`T`$. In fact with $`v=dz`$ the real differential for the pair, divided by $`R`$, is
```math
 r^\eta\left((a_l+b_l)r\cos(l(\alpha_0-\theta))\,d\phi
 -(a_l-b_l)\sin(l(\alpha_0-\theta))\,dr\right)
 =
 d\left[-\frac{a_l+b_l}{l} r^{1+\eta}\sin(l(\alpha_0-\theta))\right].
```
The identity uses (4) and the primitive extends with zero derivative at $`z=0`$. For constant weights the $`L_m`$ sum to zero by linearity. Subtract these two identities to replace the weights by their values at any $`z_T\in T`$ at a cost $`O(e_T\max_m\operatorname{osc}_T W_m)`$. By (3),
```math
 \sum_{\partial T} I(p,v)\le
 (1+O(\sqrt\Delta/D))C E_T+
 O(e_T\max_m\operatorname{osc}_T W_m).
```

The last error sums to $`O(1)`$. In a central disk of radius 4 the oscillation is $`O(R^{-\eta})`$ on the triangles meeting it. In dyadic annuli $`L\le |z_T|<2L`$, $`4\le L\le R/16`$, it is $`O(R^{-\eta}L^{\eta-1})`$. A concentric square of side $`5L`$ contains all those $`z_T`$ and is well inside $`K`$ for large $`R`$. Section 2 bounds the cost per annulus by $`O((L/R)^\eta)`$, a summable sequence as the scale decreases. For the rest use $`O(1/R)`$ and the global estimate for $`\sum e_T`$.

Internal edges cancel. On the counterclockwise boundary, with $`v`$ a unit edge of angle $`\alpha`$, we have $`r=1+O(\sqrt\Delta/D)`$ and $`\cos(\alpha-\theta)=s/|z|=1+O(\sqrt\Delta/D)`$ throughout that edge. Hence each $`\cos(m(\alpha-\theta))=1+O(\sqrt\Delta/D)`$. The integrated boundary sum is $`Sk+O(\sqrt\Delta)`$. Since $`E=O(D)`$, we get
```math
 CE\ge Sk-O(1+\sqrt\Delta),\qquad E+\Delta\ge (S/C)k-O(1).
```
The second inequality uses that $`u^2-O(u)`$ is bounded below for $`u\ge0`$. Inserting it in (5) proves (1).

## 4. Certificate for the local inequality

The proof for (3) uses the C++20 file [verify_bound.cpp](../../../../research/archives/boundary-2026-12-18/verify_bound.cpp). Only the resulting coefficients matter. To find them I optimized finite samples of the linear constraints (3) and (4), refined on violated constraints, then rounded preserving (4). The finite sample and the optimizer are not used in the certificate.

Write $`X=(x,y,z)`$ and $`X_i`$ for its entries in this paragraph. Use unit directions
```math
 u_1=(z+x-y+i\sqrt H)/(2\sqrt{xz}),\quad
 u_2=(z+y-x-i\sqrt H)/(2\sqrt{yz}),\quad u_3=-1.
```
The sides $`\sqrt{X_i}u_i`$ close. Rotating only shifts $`t`$ and conjugation replaces $`t`$ by $`-t`$ in the real sum. Reversal changes the sign, so this choice covers all cases. Now $`S_m=\sum_i A_m(X_i)u_i^m`$.

In the space of triples define vertices
```math
 A=(1,1,1),\ B=(1,1,3),\ C_0=(1,2,4),\
 D_0=(1,4,4),\ E_0=(4,4,4),\ F=(3/2,3/2,4).
```
The polytope (2) is covered by $`ABC_0F`$, $`AC_0D_0F`$ and $`AD_0E_0F`$. These are cones from $`A`$ over the two facets not containing it, splitting $`z=4`$ on $`D_0F`$. A subdivision replaces one edge by its two halves, keeping the other two vertices for each child.

For either sign and each $`t`$ set
```math
 f(X)=C E_T\pm\operatorname{Re}\sum_m e^{imt}S_m(T).
```
The checker obtains simultaneous lower bounds $`\mu_i\ge0`$ on $`f`$ at the four vertices $`P_i`$ of a tetrahedron, as follows. At $`A,B`$ take zero by §1. At each other vertex compute the complex $`S_m`$ with intervals. On the first quadrant take the grid $`\tan(t/2)=j/560`$ for $`0\le j\le560`$ with stride $`q\in\{16,4,1\}`$ and add the grid translated by $`\pi/2`$. The two duplicate endpoints can be dropped since the absolute value has period $`\pi`$. All sines and cosines at grid points are rational. The gap is at most $`2q/560`$ since the derivative of $`2\arctan u`$ is at most 2. Linear interpolation on each gap bounds the real sum in absolute value by its maximum grid absolute value plus
```math
 \frac{q^2}{2\cdot560^2}
 \sum_m m^2(|\operatorname{Re} S_m|+|\operatorname{Im} S_m|).
```
This uses the second derivative bound times gap squared divided by 8, separately for both signs. Subtract that upper bound from a lower bound for $`CE_T`$. Finer grids are tried when the coarse lower margin is small.

For the interior test let $`M_{ij}`$ bound $`f''`$ from above throughout this tetrahedron in direction $`d=P_i-P_j`$ using parameter $`X+td`$. If
```math
 M_{ij}\le2(\mu_i+\mu_j)\qquad(i<j), \tag{6}
```
the tetrahedron passes. Indeed in barycentric coordinates $`\lambda_i`$ set
```math
 Q=\sum_i\lambda_i\mu_i-\tfrac12\sum_{i<j}M_{ij}\lambda_i\lambda_j .
```
Then $`f-Q`$ is concave along each direction of transfer between two coordinates. From each interior point of a positive-dimensional face, transfer between two of its positive coordinates to the endpoints of the interval. Those endpoints are on lower-dimensional faces. Induction from the vertices gives $`f-Q\ge0`$. By (6), $`Q\ge\sum_i\lambda_i^2\mu_i\ge0`$.

Here are the derivative formulas for the test. Primes on $`H`$ and angles are along $`d`$, on $`A_m`$ in its scalar argument. The area term has second derivative at most $`CH''/(8\sqrt H)`$ since the omitted term is nonpositive. Write $`u_i=e^{i\psi_i}`$. The modulus of the second derivative of $`A_m(X_i)u_i^m`$ is bounded by
```math
 |A_m''|d_i^2+2m|A_m'||d_i\psi_i'|
 +|A_m|\left(m^2|\psi_i'|^2+m|\psi_i''|\right).
```
Use $`\psi_3'=0`$. For the other two set $`B_i=z+X_i-X_{3-i}`$ and $`G_i=4X_i z\sqrt H`$. Differentiation of the argument gives
```math
 |\psi_i'|=|B_iH'/2-H B_i'|/G_i,
```
```math
 |\psi_i''|\le\frac{|B_iH''-B_i'H'|}{2G_i}
 +|\psi_i'|\left(\frac{|H'|}{2H}+\frac{|d_i|}{X_i}+\frac{|d_3|}{z}\right).
```
The intervals use the coordinate ranges over the tetrahedron, intersecting the interval for $`H`$ with $`[3,\infty)`$ by (2). The test may subdivide first if any coordinate spans more than 1. All remaining leaves pass (6).

The code scales endpoints by $`2^{43}`$. Multiplication and reciprocals use 128-bit intermediates with directed rounding, including the C++20 floor convention for signed right shift. Stored interval magnitudes are checked against $`2^{61}`$ in scaled units. A floating square root supplies only a guess. The two integer square inequalities verify the floor before use. Midpoint subdivisions must remain exact. The reported result requires a successful process exit.

### Reproduction

Run in this directory with a new output filename.

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -Wconversion -Werror verify_bound.cpp -o verify_bound && ./verify_bound
~~~

I obtained these cumulative counts with GCC 16.2.1 and Clang 23.1.5. The Clang build used undefined-behaviour sanitization with recovery disabled.

~~~
checked 25835 tetrahedra, 12918 leaves, depth 32
checked 68278 tetrahedra, 34140 leaves, depth 32
checked 103741 tetrahedra, 51872 leaves, depth 32
~~~

The SHA-256 of [verify_bound.cpp](../../../../research/archives/boundary-2026-12-18/verify_bound.cpp) was 11f095d31e30ed6021df0dd782fefeb707fa07e7875c4df339f2c0766c936413. As a negative control, changing $`C`$ to $`0.900`$ gave a rejection at $`(1,2,4)`$. The two builds test implementation behaviour. The argument and its transcription still merit independent review.
